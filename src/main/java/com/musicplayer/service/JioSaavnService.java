package com.musicplayer.service;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.stereotype.Service;

import javax.crypto.Cipher;
import javax.crypto.spec.SecretKeySpec;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.Base64;

@Service
public class JioSaavnService {

    private static final String DES_KEY = "38346591";
    private final ObjectMapper objectMapper = new ObjectMapper();

    /**
     * Resolves the direct, high-quality audio streaming URL from JioSaavn page URL.
     */
    public String resolveStreamUrl(String jiosaavnUrl) {
        // Try calling unofficial JioSaavn APIs first for direct, high-fidelity streams
        String resolved = resolveViaUnofficialApi(jiosaavnUrl);
        if (resolved != null && !resolved.trim().isEmpty()) {
            return resolved;
        }

        // Fallback: local DES decryption logic
        try {
            String token = extractToken(jiosaavnUrl);
            if (token == null) {
                return null;
            }

            // Call JioSaavn WebAPI to fetch details by token
            String apiUrl = "https://www.jiosaavn.com/api.php?__call=webapi.get&token=" + token + "&type=song&_format=json&_marker=0&ctx=web64s";
            String jsonResponse = makeHttpRequest(apiUrl);
            if (jsonResponse == null || jsonResponse.trim().isEmpty()) {
                return null;
            }

            JsonNode rootNode = objectMapper.readTree(jsonResponse);
            
            // Check if response is a list or single object
            JsonNode songNode = rootNode;
            if (rootNode.isArray() && rootNode.size() > 0) {
                songNode = rootNode.get(0);
            } else if (rootNode.has("songs") && rootNode.get("songs").isArray() && rootNode.get("songs").size() > 0) {
                songNode = rootNode.get("songs").get(0);
            }

            if (songNode.has("encrypted_media_url")) {
                String encryptedUrl = songNode.get("encrypted_media_url").asText();
                String decryptedUrl = decryptDes(encryptedUrl);
                if (decryptedUrl != null) {
                    // Upgrade quality to 320kbps or 160kbps if possible
                    decryptedUrl = decryptedUrl.replace("_96.mp4", "_320.mp4")
                                               .replace("_96.m4a", "_320.m4a")
                                               .replace("_160.mp4", "_320.mp4")
                                               .replace("_160.m4a", "_320.m4a")
                                               .replace("http://", "https://");
                    return decryptedUrl;
                }
            }
        } catch (Exception e) {
            System.err.println("Failed to resolve JioSaavn stream URL: " + e.getMessage());
        }
        return null;
    }

    /**
     * Resolves the actual lyrics from JioSaavn.
     */
    public String resolveLyrics(String jiosaavnUrl) {
        // Try calling unofficial JioSaavn APIs first for lyrics
        String resolvedLyrics = resolveLyricsViaUnofficialApi(jiosaavnUrl);
        if (resolvedLyrics != null && !resolvedLyrics.trim().isEmpty()) {
            return resolvedLyrics;
        }

        // Fallback: local official lyrics fetch
        try {
            String token = extractToken(jiosaavnUrl);
            if (token == null) {
                return null;
            }

            // Call JioSaavn WebAPI to fetch details
            String apiUrl = "https://www.jiosaavn.com/api.php?__call=webapi.get&token=" + token + "&type=song&_format=json&_marker=0&ctx=web64s";
            String jsonResponse = makeHttpRequest(apiUrl);
            if (jsonResponse == null || jsonResponse.trim().isEmpty()) {
                return null;
            }

            JsonNode rootNode = objectMapper.readTree(jsonResponse);
            JsonNode songNode = rootNode;
            if (rootNode.isArray() && rootNode.size() > 0) {
                songNode = rootNode.get(0);
            } else if (rootNode.has("songs") && rootNode.get("songs").isArray() && rootNode.get("songs").size() > 0) {
                songNode = rootNode.get("songs").get(0);
            }

            if (songNode.has("has_lyrics") && "true".equalsIgnoreCase(songNode.get("has_lyrics").asText())) {
                String lyricsId = songNode.has("lyrics_id") ? songNode.get("lyrics_id").asText() : null;
                if (lyricsId == null && songNode.has("id")) {
                    lyricsId = songNode.get("id").asText();
                }
                
                if (lyricsId != null) {
                    String lyricsApiUrl = "https://www.jiosaavn.com/api.php?__call=lyrics.getLyrics&lyrics_id=" + lyricsId + "&_format=json";
                    String lyricsJson = makeHttpRequest(lyricsApiUrl);
                    if (lyricsJson != null && !lyricsJson.trim().isEmpty()) {
                        JsonNode lyricsNode = objectMapper.readTree(lyricsJson);
                        if (lyricsNode.has("lyrics")) {
                            return lyricsNode.get("lyrics").asText();
                        }
                    }
                }
            }
        } catch (Exception e) {
            System.err.println("Failed to resolve JioSaavn lyrics: " + e.getMessage());
        }
        return null;
    }

    private String resolveViaUnofficialApi(String jiosaavnUrl) {
        String[] apiBases = {
            "https://saavn.dev/api/songs?link=",
            "https://saavn.sumit.co/api/songs?link="
        };

        for (String base : apiBases) {
            try {
                String apiUrl = base + URLEncoder.encode(jiosaavnUrl, StandardCharsets.UTF_8.name());
                String jsonResponse = makeHttpRequest(apiUrl);
                if (jsonResponse != null && !jsonResponse.trim().isEmpty()) {
                    JsonNode root = objectMapper.readTree(jsonResponse);
                    JsonNode dataNode = null;
                    if (root.has("data")) {
                        dataNode = root.get("data");
                    }
                    
                    if (dataNode != null && dataNode.isArray() && dataNode.size() > 0) {
                        JsonNode songNode = dataNode.get(0);
                        if (songNode.has("downloadUrl") && songNode.get("downloadUrl").isArray()) {
                            JsonNode downloadArray = songNode.get("downloadUrl");
                            if (downloadArray.size() > 0) {
                                // Get the highest quality (last item)
                                JsonNode highestQualityNode = downloadArray.get(downloadArray.size() - 1);
                                if (highestQualityNode.has("url")) {
                                    String streamUrl = highestQualityNode.get("url").asText();
                                    if (streamUrl != null && !streamUrl.trim().isEmpty()) {
                                        return streamUrl;
                                    }
                                }
                            }
                        }
                    }
                }
            } catch (Exception e) {
                System.err.println("Failed to resolve URL via base " + base + ": " + e.getMessage());
            }
        }
        return null;
    }

    private String resolveLyricsViaUnofficialApi(String jiosaavnUrl) {
        String[] apiBases = {
            "https://saavn.dev/api/songs?link=",
            "https://saavn.sumit.co/api/songs?link="
        };

        for (String base : apiBases) {
            try {
                String apiUrl = base + URLEncoder.encode(jiosaavnUrl, StandardCharsets.UTF_8.name());
                String jsonResponse = makeHttpRequest(apiUrl);
                if (jsonResponse != null && !jsonResponse.trim().isEmpty()) {
                    JsonNode root = objectMapper.readTree(jsonResponse);
                    JsonNode dataNode = null;
                    if (root.has("data")) {
                        dataNode = root.get("data");
                    }
                    
                    if (dataNode != null && dataNode.isArray() && dataNode.size() > 0) {
                        JsonNode songNode = dataNode.get(0);
                        if (songNode.has("lyrics")) {
                            JsonNode lyricsNode = songNode.get("lyrics");
                            if (lyricsNode.isObject() && lyricsNode.has("lyrics")) {
                                return lyricsNode.get("lyrics").asText();
                            } else if (lyricsNode.isTextual()) {
                                return lyricsNode.asText();
                            }
                        }
                    }
                }
            } catch (Exception e) {
                System.err.println("Failed to resolve lyrics via base " + base + ": " + e.getMessage());
            }
        }
        return null;
    }


    private String extractToken(String jiosaavnUrl) {
        try {
            // e.g. https://www.jiosaavn.com/song/anuvanuvuu/MSZaSwIHfGM
            // Strip any query parameters
            String cleanUrl = jiosaavnUrl;
            int queryIdx = cleanUrl.indexOf('?');
            if (queryIdx != -1) {
                cleanUrl = cleanUrl.substring(0, queryIdx);
            }
            
            String[] parts = cleanUrl.split("/");
            if (parts.length > 0) {
                return parts[parts.length - 1].trim();
            }
        } catch (Exception e) {
            // Ignore
        }
        return null;
    }

    private String makeHttpRequest(String urlString) {
        HttpURLConnection conn = null;
        try {
            URL url = new URL(urlString);
            conn = (HttpURLConnection) url.openConnection();
            conn.setRequestMethod("GET");
            conn.setRequestProperty("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36");
            conn.setConnectTimeout(8000);
            conn.setReadTimeout(8000);

            int responseCode = conn.getResponseCode();
            if (responseCode == HttpURLConnection.HTTP_OK) {
                BufferedReader in = new BufferedReader(new InputStreamReader(conn.getInputStream(), StandardCharsets.UTF_8));
                StringBuilder response = new StringBuilder();
                String inputLine;
                while ((inputLine = in.readLine()) != null) {
                    response.append(inputLine);
                }
                in.close();
                return response.toString();
            }
        } catch (Exception e) {
            System.err.println("HTTP request failed: " + urlString + " - " + e.getMessage());
        } finally {
            if (conn != null) {
                conn.disconnect();
            }
        }
        return null;
    }

    private String decryptDes(String encryptedText) {
        try {
            SecretKeySpec keySpec = new SecretKeySpec(DES_KEY.getBytes(StandardCharsets.UTF_8), "DES");
            Cipher cipher = Cipher.getInstance("DES/ECB/PKCS5Padding");
            cipher.init(Cipher.DECRYPT_MODE, keySpec);
            byte[] decodedBytes = Base64.getDecoder().decode(encryptedText.trim());
            byte[] decryptedBytes = cipher.doFinal(decodedBytes);
            return new String(decryptedBytes, StandardCharsets.UTF_8);
        } catch (Exception e) {
            System.err.println("DES decryption failed: " + e.getMessage());
            return null;
        }
    }
}
