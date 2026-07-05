/* ==========================================================================
   MUSIC PLAYER - APPLICATION STATE & DATA (DYNAMICALLY SCANNED FROM PAGE)
   ========================================================================== */
const TRANSLATIONS = {
    en: {
        side_home: "Home",
        side_playlists: "Playlists",
        side_favorites: "Favorites",
        side_albums: "Albums",
        side_artists: "Artists",
        side_profile: "Profile",
        side_admin: "Admin Panel",
        side_theme_light: "Light Mode",
        side_theme_dark: "Dark Mode",
        nav_search: "Search by title, artist, album, or genre...",
        nav_shortcuts_label: "Shortcuts:",
        nav_shortcut_play: "Play/Pause",
        nav_shortcut_mute: "Mute",
        nav_shortcut_prevnext: "Prev/Next",
        nav_my_profile: "My Profile",
        nav_admin_dashboard: "Admin Dashboard",
        nav_logout: "Log Out",
        hero_badge: "FEATURED ALBUM",
        hero_title_devara: "Devara (Part 1)",
        hero_desc_devara: "Anirudh Ravichander's epic musical wave, featuring the high-energy 'Fear Song' and romantic melodies.",
        hero_title_kalki: "Kalki 2898 AD",
        hero_desc_kalki: "Santhosh Narayanan's futuristic sci-fi soundscape, featuring 'Bhairava Anthem' and epic themes.",
        hero_title_tillu: "Tillu Square",
        hero_desc_tillu: "Ram Miriyala and Achu Rajamani's ultimate party hits, featuring the sensational 'Radhika' and 'Ticket Eh Konakunda'.",
        hero_btn: "Listen Now",
        cat_all: "All Music",
        tab_queue: "Queue",
        tab_lyrics: "Lyrics",
        tab_recents: "History",
        queue_header: "Playback Queue",
        lyrics_header: "Lyrics Sync",
        lyrics_toggle_btn: "Hide Lyrics",
        lyrics_toggle_btn_show: "Show Lyrics",
        lyrics_placeholder: "Select a song to display lyrics.",
        recents_header: "Recently Played"
    },
    te: {
        side_home: "హోమ్",
        side_playlists: "ప్లేలిస్ట్‌లు",
        side_favorites: "ఇష్టమైనవి",
        side_albums: "ఆల్బమ్‌లు",
        side_artists: "కళాకారులు",
        side_profile: "ప్రొఫైల్",
        side_admin: "అడ్మిన్ ప్యానెల్",
        side_theme_light: "లైట్ మోడ్",
        side_theme_dark: "డార్క్ మోడ్",
        nav_search: "పాట, కళాకారుడు లేదా ఆల్బమ్ ద్వారా వెతకండి...",
        nav_shortcuts_label: "షార్ట్‌కట్‌లు:",
        nav_shortcut_play: "ప్లే/పాజ్",
        nav_shortcut_mute: "మ్యూట్",
        nav_shortcut_prevnext: "మునుపటి/తదుపరి",
        nav_my_profile: "నా ప్రొఫైల్",
        nav_admin_dashboard: "అడ్మిన్ డాష్‌బోర్డ్",
        nav_logout: "లాగ్ అవుట్",
        hero_badge: "ప్రత్యేక ఆల్బమ్",
        hero_title_devara: "దేవర (పార్ట్ 1)",
        hero_desc_devara: "అనిరుధ్ రవిచందర్ సృష్టించిన అద్భుతమైన సంగీత సంచలనం, హై-ఎనర్జీ 'ఫియర్ సాంగ్' మరియు శృంగార లయలు.",
        hero_title_kalki: "కల్కి 2898 AD",
        hero_desc_kalki: "సంతోష్ నారాయణన్ సృష్టించిన భవిష్యత్ సైన్స్ ఫిక్షన్ ధ్వని, 'భైరవ ఆంథెమ్' మరియు అద్భుతమైన థీమ్స్.",
        hero_title_tillu: "టిల్లు స్క్వేర్",
        hero_desc_tillu: "రామ్ మిరియాల మరియు అచ్చు రాజమణిల అద్భుతమైన పార్టీ హిట్స్, 'రాధిక' మరియు 'టికెట్ ఏ కొనకుండా' పాటలతో.",
        hero_btn: "ఇప్పుడే వినండి",
        cat_all: "అన్ని పాటలు",
        tab_queue: "వరుస క్రమం",
        tab_lyrics: "సాహిత్యం",
        tab_recents: "చరిత్ర",
        queue_header: "ప్లేబ్యాక్ క్యూ",
        lyrics_header: "లిరిక్స్ సింక్",
        lyrics_toggle_btn: "లిరిక్స్ దాచు",
        lyrics_toggle_btn_show: "లిరిక్స్ చూపు",
        lyrics_placeholder: "సాహిత్యాన్ని ప్రదర్శించడానికి ఒక పాటను ఎంచుకోండి.",
        recents_header: "ఇటీవల ప్లే చేసినవి"
    },
    hi: {
        side_home: "होम",
        side_playlists: "प्लेलिस्ट",
        side_favorites: "पसंदीदा",
        side_albums: "एल्बम",
        side_artists: "कलाकार",
        side_profile: "प्रोफ़ाइल",
        side_admin: "एडमिन पैनल",
        side_theme_light: "लाइट मोड",
        side_theme_dark: "डार्क मोड",
        nav_search: "गीत, कलाकार, एल्बम या शैली से खोजें...",
        nav_shortcuts_label: "शॉर्टकट:",
        nav_shortcut_play: "प्ले/पॉज़",
        nav_shortcut_mute: "म्यूट",
        nav_shortcut_prevnext: "पिछला/अगला",
        nav_my_profile: "मेरी प्रोफ़ाइल",
        nav_admin_dashboard: "एडमिन डैशबोर्ड",
        nav_logout: "लॉग आउट",
        hero_badge: "फीचर्ड एल्बम",
        hero_title_devara: "देवरा (भाग 1)",
        hero_desc_devara: "अनिरुद्ध रविचंदर की महाकाव्य संगीतमय लहर, जिसमें उच्च ऊर्जा वाला 'फियर सॉन्ग' और रोमांटिक धुनें शामिल हैं।",
        hero_title_kalki: "कल्कि 2898 एडी",
        hero_desc_kalki: "संतोष नारायणन का भविष्यवादी विज्ञान-कथा संगीत, जिसमें 'भैरव एंथम' और महाकाव्य थीम शामिल हैं।",
        hero_title_tillu: "टिल्लू स्क्वायर",
        hero_desc_tillu: "राम मिरियाला और अचू राजामणि के शानदार पार्टी हिट्स, जिसमें 'राधिका' और 'टिकट एह कोनाकुंडा' शामिल हैं।",
        hero_btn: "अभी सुनें",
        cat_all: "सभी संगीत",
        tab_queue: "कतार",
        tab_lyrics: "लिरिक्स",
        tab_recents: "इतिहास",
        queue_header: "प्लेबैक कतार",
        lyrics_header: "लिरिक्स सिंक",
        lyrics_toggle_btn: "लिरिक्स छुपाएं",
        lyrics_toggle_btn_show: "लिरिक्स दिखाएं",
        lyrics_placeholder: "लिरिक्स देखने के लिए कोई गाना चुनें।",
        recents_header: "हाल ही में चलाए गए"
    }
};

const SONG_TRANSLATIONS = {
    te: {
        // Songs
        "Anuvanuvuu": "అనువనువూ",
        "Suttamla Soosi": "చుట్టంలా చూసి",
        "Ola Olaala Ala": "ఓలా ఓలాలా అలా",
        "Radhika": "రాధికా",
        "Nijame Ne Chebutunna": "నిజమే నే చెబుతున్నా",
        "Oka Maru Kalisina Andam": "ఒక మారు కలిసిన అందం",
        "College Papa": "కాలేజ్ పాప",
        "O Rendu Prema Meghaalila": "ఓ రెండు ప్రేమ మేఘాలిలా",
        "Mastaaru Mastaaru": "మాస్టారు మాస్టారు",
        "Fear Song": "ఫియర్ సాంగ్",
        "Chuttamalle": "చుట్టమల్లే",
        "Soura": "సౌరా",
        "Bhairava Anthem": "భైరవ ఆంథెమ్",
        "Theme of Kalki": "థీమ్ ఆఫ్ కల్కి",
        "Ta Takkara": "తా టక్కర",
        "Veera Dheera": "వీర ధీర",
        "Kurchi Madathapetti": "కుర్చీ మడతపెట్టి",
        "Jalsa Jalsa": "జల్సా జల్సా",
        "Ammaiye Sannaga": "అమ్మాయే సన్నగా",
        "Nee Yadalo Naaku": "నీ యదలో నాకు",
        "Oh Sita Hey Rama": "ఓ సీత హే రామ",
        "Samajavaragamana": "సమాజవరగమన",
        "Ramuloo Ramulaa": "రాములో రాములా",
        "Butta Bomma": "బుట్ట బొమ్మ",
        "Srivalli": "శ్రీవల్లి",
        "Oo Antava Oo Oo Antava": "ఊ అంటావా ఊ ఊ అంటావా",
        "Saami Saami": "సామీ సామీ",
        
        // Artists
        "Arijit Singh": "అర్జిత్ సింగ్",
        "Anurag Kulkarni": "అనురాగ్ కులకర్ణి",
        "Sid Sriram": "సిద్ శ్రీరామ్",
        "Ram Miriyala": "రామ్ మిరియాల",
        "Karthik": "కార్తీక్",
        "Anirudh Ravichander": "అనిరుధ్ రవిచందర్",
        "Santhosh Narayanan": "సంతోష్ నారాయణన్",
        "Sunny M.R.": "సన్నీ ఎమ్.ఆర్.",
        "Yuvan Shankar Raja": "యువన్ శంకర్ రాజా",
        "Ranina Reddy": "రణీనా రెడ్డి",
        "N.C. Karunya": "ఎన్.సి. కారుణ్య",
        "Bheems Ceciroleo": "భీమ్స్ సిసిరోలియో",
        "Keerthana Sharma": "కీర్తన శర్మ",
        "Vijai Bulganin": "విజయ్ బుల్గానిన్",
        "Sreerama Chandra": "శ్రీరామ చంద్ర",
        "G.V. Prakash Kumar": "జి.వి. ప్రకాష్ కుమార్",
        "Shweta Mohan": "శ్వేతా మోహన్",
        "Sunny M.R. & Arijit Singh": "సన్నీ ఎమ్.ఆర్. & అర్జిత్ సింగ్",
        "Anurag Kulkarni & Yuvan Shankar Raja": "అనురాగ్ కులకర్ణి & యువన్ శంకర్ రాజా",
        "Ranina Reddy & N.C. Karunya": "రణీనా రెడ్డి & ఎన్.సి. కారుణ్య",
        "Bheems Ceciroleo & Keerthana Sharma": "భీమ్స్ సిసిరోలియో & కీర్తన శర్మ",
        "Vijai Bulganin & Sreerama Chandra": "విజయ్ బుల్గానిన్ & శ్రీరామ చంద్ర",
        "G.V. Prakash Kumar & Shweta Mohan": "జి.వి. ప్రకాష్ కుమార్ & శ్వేతా మోహన్",
        "Anurag KulkarniYuvan Shankar Raja": "అనురాగ్ కులకర్ణి & యువన్ శంకర్ రాజా",
        "Ranina ReddyN.C. Karunya": "రణీనా రెడ్డి & ఎన్.సి. కారుణ్య",
        "Bheems CeciroleoKeerthana Sharma": "భీమ్స్ సిసిరోలియో & కీర్తన శర్మ",
        "Vijai BulganinSreerama Chandra": "విజయ్ బుల్గానిన్ & శ్రీరామ చంద్ర",
        "G.V. Prakash KumarShweta Mohan": "జి.వి. ప్రకాష్ కుమార్ & శ్వేతా మోహన్",
        
        // Albums
        "Om Bheem Bush": "ఓం భీమ్ బుష్",
        "Gangs Of Godavari": "గ్యాంగ్స్ ఆఫ్ గోదావరి",
        "Orange": "ఆరెంజ్",
        "Tillu Square": "టిల్లు స్క్వేర్",
        "Ooru Peru Bhairavakona": "ఊరు పేరు భైరవకోన",
        "Ghajini": "గజిని",
        "MAD": "మ్యాడ్",
        "Baby": "బేబీ",
        "Sir": "సర్",
        "Devara Part 1": "దేవర పార్ట్ 1",
        "Kalki 2898 AD": "కల్కి 2898 AD",
        "Pushpa": "పుష్ప",
        "Single": "సింగిల్"
    },
    hi: {
        // Songs
        "Anuvanuvuu": "अनुवनुवू",
        "Suttamla Soosi": "सुट्टमला सूसी",
        "Ola Olaala Ala": "ओला ओलाला अला",
        "Radhika": "राधिका",
        "Nijame Ne Chebutunna": "निजमे ने चेबुतुन्ना",
        "Oka Maru Kalisina Andam": "ओका मारू कलीसिना अंदम",
        "College Papa": "कॉलेज पापा",
        "O Rendu Prema Meghaalila": "ओ रेंडु प्रेमा मेघालीला",
        "Mastaaru Mastaaru": "मास्तारू मास्तारू",
        "Fear Song": "फियर सॉन्ग",
        "Chuttamalle": "चुट्टमल्ले",
        "Soura": "सौरा",
        "Bhairava Anthem": "भैरव एंथम",
        "Theme of Kalki": "थीम ऑफ कल्कि",
        "Ta Takkara": "ता टक्करा",
        "Veera Dheera": "वीरा धीरा",
        "Kurchi Madathapetti": "कुर्सी मडतपेट्टी",
        "Jalsa Jalsa": "जलसा जलसा",
        "Ammaiye Sannaga": "अम्माये सन्नगा",
        "Nee Yadalo Naaku": "नी यादलो नाकु",
        "Oh Sita Hey Rama": "ओ सीता हे रामा",
        "Samajavaragamana": "समाजवरगमना",
        "Ramuloo Ramulaa": "रामुलो रामुला",
        "Butta Bomma": "बुट्टा बोम्मा",
        "Srivalli": "श्रीवल्ली",
        "Oo Antava Oo Oo Antava": "ऊ अंटावा ऊ ऊ अंटावा",
        "Saami Saami": "सामी सामी",
        
        // Artists
        "Arijit Singh": "अरिजीत सिंह",
        "Anurag Kulkarni": "अनुराग कुलकर्णी",
        "Sid Sriram": "सिड श्रीराम",
        "Ram Miriyala": "राम मिरियाला",
        "Karthik": "कार्तिक",
        "Anirudh Ravichander": "अनिरुद्ध रविचंदर",
        "Santhosh Narayanan": "संतोष नारायणन",
        "Sunny M.R.": "सन्नी एम.आर.",
        "Yuvan Shankar Raja": "युवान शंकर राजा",
        "Ranina Reddy": "रनीना रेड्डी",
        "N.C. Karunya": "एन.सी. कारुण्या",
        "Bheems Ceciroleo": "भीम्स सिसिरोलियो",
        "Keerthana Sharma": "कीर्तना शर्मा",
        "Vijai Bulganin": "विजय बुलगानिन",
        "Sreerama Chandra": "श्रीरामा चंद्र",
        "G.V. Prakash Kumar": "जी.वी. प्रकाश कुमार",
        "Shweta Mohan": "श्वेता मोहन",
        "Sunny M.R. & Arijit Singh": "सन्नी एम.आर. & अरिजीत सिंह",
        "Anurag Kulkarni & Yuvan Shankar Raja": "अनुराग कुलकर्णी & युवान शंकर राजा",
        "Ranina Reddy & N.C. Karunya": "रनीना रेड्डी & एन.सी. कारुण्या",
        "Bheems Ceciroleo & Keerthana Sharma": "भीम्स सिसिरोलियो & कीर्तना शर्मा",
        "Vijai Bulganin & Sreerama Chandra": "विजय बुलगानिन & श्रीरामा चंद्र",
        "G.V. Prakash Kumar & Shweta Mohan": "जी.वी. प्रकाश कुमार & श्वेता मोहन",
        "Anurag KulkarniYuvan Shankar Raja": "अनुराग कुलकर्णी & युवान शंकर राजा",
        "Ranina ReddyN.C. Karunya": "रनीना रेड्डी & एन.सी. कारुण्या",
        "Bheems CeciroleoKeerthana Sharma": "भीम्स सिसिरोलियो & कीर्तना शर्मा",
        "Vijai BulganinSreerama Chandra": "विजय बुलगानिन & श्रीरामा चंद्र",
        "G.V. Prakash KumarShweta Mohan": "जी.वी. प्रकाश कुमार & श्वेता मोहन",
        
        // Albums
        "Om Bheem Bush": "ओम भीम बुश",
        "Gangs Of Godavari": "गैंग्स ऑफ गोदावरी",
        "Orange": "ऑरेंज",
        "Tillu Square": "टिल्लू स्क्वायर",
        "Ooru Peru Bhairavakona": "ऊरु पेरु भैरवकोना",
        "Ghajini": "गजिनी",
        "MAD": "मैड",
        "Baby": "बेबी",
        "Sir": "सर",
        "Devara Part 1": "देवरा भाग 1",
        "Kalki 2898 AD": "कल्कि 2898 एडी",
        "Pushpa": "पुष्पा",
        "Single": "सिंगल"
    }
};

let currentLang = "en";
let queue = [];
let currentSongIndex = -1;
let isPlaying = false;
let isMuted = false;
let volume = 0.8; // 0.0 to 1.0
let repeatMode = "none"; // none | all | one
let shuffleMode = false;
let parsedLyrics = []; // Array of { time, text }
let activeLyricIndex = -1;
let isLyricsHidden = false;

// Native Audio Element
const audio = document.getElementById("audio-element");

// Fallback Synthesizer Engine (Web Audio API)
class WebAudioSynth {
    constructor() {
        this.ctx = null;
        this.isPlaying = false;
        this.startTime = 0;
        this.pausedTime = 0;
        this.schedulerInterval = null;
        this.bpm = 100;
        this.notes = [261.63, 329.63, 392.00, 440.00, 523.25]; // C4, E4, G4, A4, C5
        this.currentBeat = 0;
        this.timerCallback = null;
        this.endedCallback = null;
    }

    init() {
        if (!this.ctx) {
            this.ctx = new (window.AudioContext || window.webkitAudioContext)();
        }
        if (this.ctx.state === 'suspended') {
            this.ctx.resume();
        }
    }

    play(bpm, notes, startAt = 0) {
        this.init();
        this.bpm = bpm || 100;
        if (notes && notes.length > 0) this.notes = notes;
        this.isPlaying = true;
        this.startTime = this.ctx.currentTime - startAt;
        this.pausedTime = 0;
        
        const beatDuration = 60 / this.bpm;
        this.currentBeat = Math.floor(startAt / beatDuration);
        
        let nextNoteTime = this.ctx.currentTime;
        
        this.schedulerInterval = setInterval(() => {
            const currentTime = this.ctx.currentTime;
            const elapsed = currentTime - this.startTime;
            
            if (this.timerCallback) {
                this.timerCallback(elapsed);
            }

            if (elapsed >= 30) { // Song limit: 30 seconds for fallback
                this.stop();
                if (this.endedCallback) this.endedCallback();
                return;
            }

            while (nextNoteTime < currentTime + 0.1) {
                this.scheduleNote(this.currentBeat, nextNoteTime);
                nextNoteTime += beatDuration;
                this.currentBeat++;
            }
        }, 50);
    }

    scheduleNote(beatIndex, time) {
        if (!this.isPlaying || !this.ctx) return;

        const noteFreq = this.notes[beatIndex % this.notes.length];
        
        const masterVolume = this.ctx.createGain();
        masterVolume.gain.setValueAtTime(volume * (isMuted ? 0 : 0.2), time);
        masterVolume.connect(this.ctx.destination);

        const osc = this.ctx.createOscillator();
        const gainNode = this.ctx.createGain();
        osc.connect(gainNode);
        gainNode.connect(masterVolume);

        const beatDuration = 60 / this.bpm;
        const attack = 0.05;
        const decay = 0.15;
        const sustain = 0.6;
        const release = 0.1;

        gainNode.gain.setValueAtTime(0, time);
        gainNode.gain.linearRampToValueAtTime(1.0, time + attack);
        gainNode.gain.exponentialRampToValueAtTime(sustain, time + attack + decay);
        gainNode.gain.setValueAtTime(sustain, time + beatDuration - release);
        gainNode.gain.linearRampToValueAtTime(0.001, time + beatDuration);

        osc.type = "sine";
        osc.frequency.setValueAtTime(noteFreq, time);
        
        const oscChord = this.ctx.createOscillator();
        const gainChord = this.ctx.createGain();
        oscChord.type = "sine";
        oscChord.frequency.setValueAtTime(noteFreq * 1.5, time);
        oscChord.connect(gainChord);
        gainChord.connect(masterVolume);
        
        gainChord.gain.setValueAtTime(0, time);
        gainChord.gain.linearRampToValueAtTime(0.2, time + attack * 2);
        gainChord.gain.linearRampToValueAtTime(0, time + beatDuration);
        
        oscChord.start(time);
        oscChord.stop(time + beatDuration);

        const oscBass = this.ctx.createOscillator();
        const gainBass = this.ctx.createGain();
        oscBass.type = "triangle";
        oscBass.frequency.setValueAtTime(noteFreq / 2.0, time);
        oscBass.connect(gainBass);
        gainBass.connect(masterVolume);

        gainBass.gain.setValueAtTime(0, time);
        gainBass.gain.linearRampToValueAtTime(0.3, time + attack);
        gainBass.gain.linearRampToValueAtTime(0, time + beatDuration * 1.5);

        oscBass.start(time);
        oscBass.stop(time + beatDuration * 1.5);

        osc.start(time);
        osc.stop(time + beatDuration);
    }

    pause() {
        if (!this.isPlaying) return;
        this.isPlaying = false;
        clearInterval(this.schedulerInterval);
        this.pausedTime = this.ctx.currentTime - this.startTime;
    }

    stop() {
        this.isPlaying = false;
        clearInterval(this.schedulerInterval);
        this.pausedTime = 0;
        this.currentBeat = 0;
    }
}

const synthPlayer = new WebAudioSynth();
let isUsingSynth = false;

// DOM Elements cache
const DOM = {
    cover: document.getElementById("player-cover"),
    title: document.getElementById("player-title"),
    artist: document.getElementById("player-artist"),
    favBtn: document.getElementById("player-fav-btn"),
    equalizer: document.getElementById("equalizer-bars"),
    currentTime: document.getElementById("current-time"),
    totalDuration: document.getElementById("total-duration"),
    seekContainer: document.getElementById("seek-container"),
    seekFill: document.getElementById("seek-fill"),
    seekHandle: document.getElementById("seek-handle"),
    volumeMuteBtn: document.getElementById("volume-mute-btn"),
    volumeIcon: document.getElementById("volume-icon"),
    volumeContainer: document.getElementById("volume-container"),
    volumeFill: document.getElementById("volume-fill"),
    volumeHandle: document.getElementById("volume-handle"),
    shuffleBtn: document.getElementById("shuffle-btn"),
    prevBtn: document.getElementById("prev-btn"),
    playBtn: document.getElementById("play-btn"),
    playIcon: document.getElementById("play-icon"),
    pauseIcon: document.getElementById("pause-icon"),
    nextBtn: document.getElementById("next-btn"),
    stopBtn: document.getElementById("stop-btn"),
    repeatBtn: document.getElementById("repeat-btn"),
    repeatBadge: document.getElementById("repeat-badge"),
    lyricsBody: document.getElementById("lyrics-body"),
    lyricsContainer: document.getElementById("lyrics-view-container"),
    toggleLyricsView: document.getElementById("toggle-lyrics-view"),
    searchInput: document.getElementById("search-input"),
    themeToggle: document.getElementById("theme-toggle"),
    themeText: document.getElementById("theme-text"),
    loadingOverlay: document.getElementById("loading-overlay"),
    toastContainer: document.getElementById("toast-container"),
    albumCoverDetail: document.getElementById("album-cover-detail"),
    showcaseAlbumName: document.getElementById("showcase-album-name"),
    showcaseArtist: document.getElementById("showcase-artist"),
    showcaseYear: document.getElementById("showcase-year"),
    glowBg: document.getElementById("glow-bg"),
    playerLoading: document.getElementById("player-loading")
};

/* ==========================================================================
   QUEUE MANAGEMENT (SCANS PAGE ROWS)
   ========================================================================== */

function scanPageForSongs() {
    const songElements = document.querySelectorAll(".song-row-item");
    queue = Array.from(songElements).map((el, index) => {
        // Find matching notes array based on title length for synth variability
        const synthNotes = [261.63, 293.66, 329.63, 349.23, 392.00, 440.00, 493.88, 523.25];
        const titleHash = el.dataset.songTitle ? el.dataset.songTitle.length : 5;
        const songNotes = [];
        for (let i = 0; i < 5; i++) {
            songNotes.push(synthNotes[(titleHash + i * 2) % synthNotes.length]);
        }

        return {
            index: index,
            id: parseInt(el.dataset.songId),
            title: el.dataset.songTitle,
            artist: el.dataset.songArtist,
            album: el.dataset.songAlbum || "Single",
            file: el.dataset.songFile,
            cover: el.dataset.songCover || "/images/default-cover.jpg",
            lyrics: el.dataset.songLyrics || "[00:00] Instrumental",
            durationSec: 165, // default fallback
            bpm: 80 + (titleHash * 3) % 60,
            synthNotes: songNotes
        };
    });
}

function selectTrackByElement(songId) {
    const trackIndex = queue.findIndex(track => track.id === songId);
    if (trackIndex !== -1) {
        loadSong(trackIndex, true);
    }
}

/* ==========================================================================
   LOCAL STORAGE PERSISTENCE
   ========================================================================== */

function initLocalStorage() {
    // Theme
    const savedTheme = localStorage.getItem("music-player-theme") || "dark-theme";
    document.body.className = savedTheme;

    // Language
    const savedLang = localStorage.getItem("saregama-lang") || "en";
    setLanguage(savedLang);

    // Volume
    const savedVolume = localStorage.getItem("music-player-volume");
    if (savedVolume !== null) {
        volume = parseFloat(savedVolume);
        updateVolumeUI(volume);
    }

    // Shuffle & Repeat
    const savedShuffle = localStorage.getItem("music-player-shuffle");
    if (savedShuffle !== null) {
        shuffleMode = JSON.parse(savedShuffle);
        if (shuffleMode && DOM.shuffleBtn) DOM.shuffleBtn.classList.add("active");
    }

    const savedRepeat = localStorage.getItem("music-player-repeat");
    if (savedRepeat !== null) {
        repeatMode = savedRepeat;
        updateRepeatUI();
    }

    // Load Last Played Song Index
    const savedLastId = localStorage.getItem("music-player-last-id");
    if (savedLastId !== null) {
        const songId = parseInt(savedLastId);
        const savedIndex = queue.findIndex(track => track.id === songId);
        if (savedIndex !== -1) {
            currentSongIndex = savedIndex;
        } else if (queue.length > 0) {
            currentSongIndex = 0;
        }
    } else if (queue.length > 0) {
        currentSongIndex = 0;
    }
}

function setLanguage(lang) {
    if (!TRANSLATIONS[lang]) lang = "en";
    currentLang = lang;
    localStorage.setItem("saregama-lang", lang);

    const activeLangSpan = document.getElementById("active-lang");
    if (activeLangSpan) {
        const langNames = { en: "English", te: "తెలుగు", hi: "हिन्दी" };
        activeLangSpan.textContent = langNames[lang];
    }

    document.querySelectorAll("[data-i18n]").forEach(el => {
        const key = el.getAttribute("data-i18n");
        if (TRANSLATIONS[lang][key]) {
            el.textContent = TRANSLATIONS[lang][key];
        }
    });

    const searchInput = document.getElementById("search-input");
    if (searchInput) {
        searchInput.placeholder = TRANSLATIONS[lang]["nav_search"];
    }

    // Update theme toggle text
    const isDark = document.body.classList.contains("dark-theme");
    updateThemeUI(isDark ? "dark-theme" : "light-theme");

    // Translate all song rows, artists, and albums
    translateMetadata();
}

function updateThemeUI(theme) {
    if (DOM.themeText) {
        const key = theme === "dark-theme" ? "side_theme_light" : "side_theme_dark";
        DOM.themeText.textContent = TRANSLATIONS[currentLang][key];
        DOM.themeText.setAttribute("data-i18n", key);
    }
}

function translateMetadata() {
    const lang = currentLang;
    
    // 1. Translate page list elements
    document.querySelectorAll(".song-row-item").forEach(row => {
        // Song Title
        const origTitle = row.getAttribute("data-song-title");
        const titleEl = row.querySelector(".song-title-mini, .song-table-title");
        if (titleEl && origTitle) {
            titleEl.textContent = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][origTitle]) || origTitle;
        }

        // Song Artist
        const origArtist = row.getAttribute("data-song-artist");
        const artistEl = row.querySelector(".song-artist-mini, .song-table-artist");
        if (artistEl && origArtist) {
            artistEl.textContent = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][origArtist]) || origArtist;
        }

        // Song Album in tables
        const origAlbum = row.getAttribute("data-song-album");
        const albumEl = row.querySelector(".song-table-album, td:nth-child(3).text-secondary");
        if (albumEl && origAlbum) {
            albumEl.textContent = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][origAlbum]) || origAlbum;
        }
    });

    // 2. Translate current playing song in main player card
    if (currentSongIndex !== -1 && queue[currentSongIndex]) {
        const song = queue[currentSongIndex];
        const translatedTitle = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][song.title]) || song.title;
        const translatedArtist = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][song.artist]) || song.artist;
        const translatedAlbum = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][song.album]) || song.album;

        if (DOM.title) DOM.title.textContent = translatedTitle;
        if (DOM.artist) DOM.artist.textContent = translatedArtist;
        if (DOM.showcaseAlbumName) DOM.showcaseAlbumName.textContent = translatedAlbum;
        if (DOM.showcaseArtist) DOM.showcaseArtist.textContent = translatedArtist;
    }
}

/* ==========================================================================
   TOAST NOTIFICATION ENGINE
   ========================================================================== */

function showToast(message, icon = "🎵") {
    const toast = document.createElement("div");
    toast.className = "toast-message";
    toast.innerHTML = `
        <div class="toast-icon">${icon}</div>
        <div class="toast-text">${message}</div>
    `;
    DOM.toastContainer.appendChild(toast);
    
    // Auto trigger fade out before removing
    setTimeout(() => {
        toast.classList.add("toast-out");
        setTimeout(() => toast.remove(), 400);
    }, 2500);
}

/* ==========================================================================
   NATIVE AUDIO & SYNTH ENGINE WRAPPER
   ========================================================================== */

function loadSong(index, startPlaying = false) {
    if (index < 0 || index >= queue.length) return;
    
    // Stop any currently playing audio stream immediately
    audio.pause();
    if (seekInterval) clearInterval(seekInterval);
    
    showPlayerLoading();
    
    currentSongIndex = index;
    const song = queue[currentSongIndex];
    localStorage.setItem("music-player-last-id", song.id);

    // Update player UI elements
    const lang = currentLang;
    const translatedTitle = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][song.title]) || song.title;
    const translatedArtist = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][song.artist]) || song.artist;
    const translatedAlbum = (SONG_TRANSLATIONS[lang] && SONG_TRANSLATIONS[lang][song.album]) || song.album;

    if (DOM.title) DOM.title.textContent = translatedTitle;
    if (DOM.artist) DOM.artist.textContent = translatedArtist;
    if (DOM.albumCoverDetail) DOM.albumCoverDetail.src = song.cover;
    if (DOM.showcaseAlbumName) DOM.showcaseAlbumName.textContent = translatedAlbum;
    if (DOM.showcaseArtist) DOM.showcaseArtist.textContent = translatedArtist;
    if (DOM.showcaseYear) DOM.showcaseYear.textContent = "2025";
    if (DOM.favBtn) DOM.favBtn.setAttribute("data-song-id", song.id);

    // Cover image mapping
    if (DOM.cover) {
        DOM.cover.src = song.cover;
        DOM.cover.onerror = () => {
            const svgGrad = `data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><defs><linearGradient id='g' x1='0%' y1='0%' x2='100%' y2='100%'><stop offset='0%' stop-color='%238a2be2'/><stop offset='100%' stop-color='%23ff007f'/></linearGradient></defs><rect width='220' height='220' fill='url(%23g)'/><text x='50%' y='50%' dominant-baseline='middle' text-anchor='middle' fill='white' font-family='sans-serif' font-weight='bold' font-size='20'>${song.title.substring(0,2)}</text></svg>`;
            DOM.cover.src = svgGrad;
            if (DOM.albumCoverDetail) DOM.albumCoverDetail.src = svgGrad;
        };
    }

    // Toggle active song row highlighting in page lists
    document.querySelectorAll(".song-row-item").forEach((row) => {
        row.classList.remove("active");
        if (parseInt(row.getAttribute("data-song-id")) === song.id) {
            row.classList.add("active");
        }
    });

    // Check if song is liked (locally checked from heart-icon-mini on page or fallback)
    updateFavoriteBtnState(song.id);

    // Glow accent category backgrounds
    const categoryColors = {
        "Lo-Fi": "hsl(270, 95%, 68%)",
        "Pop": "hsl(340, 95%, 65%)",
        "EDM": "hsl(190, 95%, 55%)",
        "Ambient": "hsl(150, 90%, 50%)"
    };
    if (DOM.glowBg) {
        const activeGenre = document.querySelector(`.song-row-item[data-song-id="${song.id}"]`)?.getAttribute("th:data-song-genre") || "Lo-Fi";
        DOM.glowBg.style.backgroundColor = categoryColors[activeGenre] || "hsl(270, 95%, 68%)";
    }

    // Reset seek progress UI
    updateProgressUI(0, song.durationSec);
    activeLyricIndex = -1;

    // Stop synthesizer if running
    synthPlayer.stop();
    isUsingSynth = false;

    // Call backend endpoints in parallel to resolve real audio streaming URL and real lyrics
    showPlayerLoading();
    Promise.all([
        fetch(`/api/songs/stream?songId=${song.id}`).then(res => {
            if (!res.ok) throw new Error("Stream API failed");
            return res.json();
        }),
        fetch(`/api/songs/lyrics?songId=${song.id}`).then(res => {
            if (!res.ok) throw new Error("Lyrics API failed");
            return res.json();
        })
    ]).then(([streamData, lyricsData]) => {
        // Set resolved stream URL
        if (streamData.success && streamData.streamUrl) {
            audio.src = streamData.streamUrl;
        } else {
            // Fallback to local cycled file
            const fileNum = ((song.id - 1) % 4) + 1;
            audio.src = `/music/song${fileNum}.mp3`;
        }
        audio.load();

        // Load resolved lyrics
        if (lyricsData.success && lyricsData.lyrics) {
            parseLRC(lyricsData.lyrics);
        } else {
            parseLRC(song.lyrics); // fallback to template
        }

        if (startPlaying) {
            playAudio();
        } else {
            pauseAudio();
            hidePlayerLoading();
        }
    }).catch(err => {
        console.error("Error loading song from backend:", err);
        // Fallback to local cycled file
        const fileNum = ((song.id - 1) % 4) + 1;
        audio.src = `/music/song${fileNum}.mp3`;
        audio.load();
        parseLRC(song.lyrics);

        if (startPlaying) {
            playAudio();
        } else {
            pauseAudio();
            hidePlayerLoading();
        }
    });
}

function updateFavoriteBtnState(songId) {
    if (!DOM.favBtn) return;
    
    // Check if the song row heart in document has favorited class
    const pageHeart = document.querySelector(`.song-row-item[data-song-id="${songId}"] .heart-icon-mini`);
    const isFav = pageHeart && pageHeart.classList.contains("favorited");
    
    if (isFav) {
        DOM.favBtn.classList.add("active");
    } else {
        DOM.favBtn.classList.remove("active");
    }
}

function playAudio() {
    isPlaying = true;
    if (DOM.playIcon) DOM.playIcon.classList.add("hidden");
    if (DOM.pauseIcon) DOM.pauseIcon.classList.remove("hidden");
    if (DOM.cover) DOM.cover.classList.add("playing");
    if (DOM.equalizer) DOM.equalizer.classList.add("active", "animating");

    const playPromise = audio.play();
    if (playPromise !== undefined) {
        playPromise.then(() => {
            hidePlayerLoading();
            // Send AJAX log recently played on successful start
            logRecentlyPlayed(queue[currentSongIndex].id);
        }).catch(err => {
            console.warn("Native audio play failed:", err);
            hidePlayerLoading();
            
            // If autoplay is blocked by browser, request user action
            if (err.name === "NotAllowedError") {
                pauseAudio();
                showToast("Autoplay blocked. Click Play to start!", "🎵");
            } else {
                // If it's a network/decoding issue, try falling back to local cycled MP3
                console.log("Attempting fallback to local MP3 file...");
                const song = queue[currentSongIndex];
                const fileNum = ((song.id - 1) % 4) + 1;
                const fallbackSrc = `/music/song${fileNum}.mp3`;
                
                if (audio.src !== window.location.origin + fallbackSrc) {
                    audio.src = fallbackSrc;
                    audio.load();
                    audio.play().then(() => {
                        logRecentlyPlayed(song.id);
                    }).catch(fallbackErr => {
                        console.error("Local MP3 fallback failed:", fallbackErr);
                    });
                }
            }
        });
    }
}

function pauseAudio() {
    isPlaying = false;
    if (DOM.playIcon) DOM.playIcon.classList.remove("hidden");
    if (DOM.pauseIcon) DOM.pauseIcon.classList.add("hidden");
    if (DOM.cover) DOM.cover.classList.remove("playing");
    if (DOM.equalizer) DOM.equalizer.classList.remove("animating");

    audio.pause();
}

function togglePlay() {
    if (queue.length === 0) return;
    if (currentSongIndex === -1) currentSongIndex = 0;
    
    if (isPlaying) {
        pauseAudio();
        showToast("Paused", "⏸️");
    } else {
        if (audio.src === "" || audio.src.endsWith("#")) {
            loadSong(currentSongIndex, true);
        } else {
            playAudio();
            showToast(`Now Playing: ${queue[currentSongIndex].title}`, "▶️");
        }
    }
}

function playNext(autoEnded = false) {
    if (queue.length === 0) return;

    if (repeatMode === "one" && autoEnded) {
        loadSong(currentSongIndex, true);
        return;
    }

    let nextIndex;
    if (shuffleMode) {
        nextIndex = Math.floor(Math.random() * queue.length);
    } else {
        nextIndex = currentSongIndex + 1;
        if (nextIndex >= queue.length) {
            if (repeatMode === "all" || !autoEnded) {
                nextIndex = 0;
            } else {
                pauseAudio();
                return;
            }
        }
    }
    loadSong(nextIndex, true);
}

function playPrev() {
    if (queue.length === 0) return;
    
    const elapsed = isUsingSynth ? synthPlayer.pausedTime : audio.currentTime;
    if (elapsed > 3) {
        if (isUsingSynth) {
            synthPlayer.stop();
            playAudio();
        } else {
            audio.currentTime = 0;
        }
        showToast("Restarted Track");
        return;
    }

    let prevIndex = currentSongIndex - 1;
    if (prevIndex < 0) {
        prevIndex = queue.length - 1;
    }
    loadSong(prevIndex, true);
}

function stopAudio() {
    pauseAudio();
    if (isUsingSynth) {
        synthPlayer.stop();
    } else {
        audio.currentTime = 0;
    }
    updateProgressUI(0, queue[currentSongIndex]?.durationSec || 30);
    showToast("Playback Stopped", "⏹️");
}

/* ==========================================================================
   SLIDERS & SEEKING LOGIC (SEEK & VOLUME)
   ========================================================================== */

function seekTo(percentage) {
    if (queue.length === 0 || currentSongIndex === -1) return;
    const song = queue[currentSongIndex];
    const duration = isUsingSynth ? 30 : (audio.duration || song.durationSec || 165);
    const newTime = percentage * duration;
    
    if (isUsingSynth) {
        const wasPlaying = isPlaying;
        synthPlayer.stop();
        synthPlayer.pausedTime = newTime;
        updateProgressUI(newTime, 30);
        if (wasPlaying) {
            playAudio();
        }
    } else {
        audio.currentTime = newTime;
    }
}

function updateProgressUI(current, total) {
    if (isNaN(current)) current = 0;
    if (isNaN(total) || total === 0) total = queue[currentSongIndex]?.durationSec || 165;
    
    if (DOM.currentTime) DOM.currentTime.textContent = formatTime(current);
    if (DOM.totalDuration) DOM.totalDuration.textContent = formatTime(total);
    
    const percent = (current / total) * 100;
    if (DOM.seekFill) DOM.seekFill.style.width = `${percent}%`;
    if (DOM.seekHandle) DOM.seekHandle.style.left = `${percent}%`;

    syncLyrics(current);
}

function formatTime(secs) {
    const minutes = Math.floor(secs / 60);
    const seconds = Math.floor(secs % 60);
    return `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
}

// Volume Controls
function updateVolume(val) {
    volume = Math.max(0, Math.min(1, val));
    localStorage.setItem("music-player-volume", volume);
    
    if (isMuted) {
        toggleMute();
    }
    updateVolumeUI(volume);
}

function updateVolumeUI(val) {
    const percent = val * 100;
    if (DOM.volumeFill) DOM.volumeFill.style.width = `${percent}%`;
    if (DOM.volumeHandle) DOM.volumeHandle.style.left = `${percent}%`;
    
    if (!isUsingSynth) {
        audio.volume = val;
    }
    
    if (DOM.volumeIcon) {
        if (val === 0 || isMuted) {
            DOM.volumeIcon.innerHTML = `<polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="23" y1="9" x2="17" y2="15"/><line x1="17" y1="9" x2="23" y2="15"/>`;
        } else if (val < 0.4) {
            DOM.volumeIcon.innerHTML = `<polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/>`;
        } else {
            DOM.volumeIcon.innerHTML = `<polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/>`;
        }
    }
}

function toggleMute() {
    isMuted = !isMuted;
    if (isMuted) {
        if (!isUsingSynth) audio.muted = true;
        updateVolumeUI(0);
        showToast("Muted", "🔇");
    } else {
        if (!isUsingSynth) audio.muted = false;
        updateVolumeUI(volume);
        showToast(`Volume: ${Math.round(volume * 100)}%`, "🔊");
    }
}

/* ==========================================================================
   LYRICS SYNC ENGINE
   ========================================================================== */

function parseLRC(text) {
    if (!text) {
        parsedLyrics = [];
        renderLyrics();
        return;
    }
    
    const lines = text.split('\n');
    parsedLyrics = lines.map(line => {
        const match = line.match(/\[(\d+):(\d+)(?:\.(\d+))?\](.*)/);
        if (match) {
            const minutes = parseInt(match[1]);
            const seconds = parseInt(match[2]);
            const ms = match[3] ? parseInt(match[3]) / 100 : 0;
            const time = minutes * 60 + seconds + ms;
            const textContent = match[4].trim();
            return { time, text: textContent };
        }
        return null;
    }).filter(Boolean);

    renderLyrics();
}

function renderLyrics() {
    if (!DOM.lyricsBody) return;
    DOM.lyricsBody.innerHTML = "";
    
    if (parsedLyrics.length === 0) {
        DOM.lyricsBody.innerHTML = `<p class="lyrics-placeholder text-secondary">Instrumental or lyrics unavailable.</p>`;
        return;
    }

    parsedLyrics.forEach((line, index) => {
        const p = document.createElement("p");
        p.className = "lyric-line";
        p.textContent = line.text;
        p.dataset.time = line.time;
        p.dataset.index = index;
        
        p.addEventListener("click", () => {
            seekTo(line.time / (isUsingSynth ? 30 : audio.duration));
        });

        DOM.lyricsBody.appendChild(p);
    });
}

function syncLyrics(currentTime) {
    if (parsedLyrics.length === 0 || !DOM.lyricsBody) return;

    let activeIndex = -1;
    for (let i = 0; i < parsedLyrics.length; i++) {
        if (currentTime >= parsedLyrics[i].time) {
            activeIndex = i;
        } else {
            break;
        }
    }

    if (activeIndex !== activeLyricIndex && activeIndex !== -1) {
        activeLyricIndex = activeIndex;
        
        const lines = DOM.lyricsBody.querySelectorAll(".lyric-line");
        lines.forEach(line => line.classList.remove("active"));

        const activeLine = lines[activeIndex];
        if (activeLine) {
            activeLine.classList.add("active");
            
            if (!isLyricsHidden && DOM.lyricsContainer) {
                activeLine.scrollIntoView({
                    behavior: 'smooth',
                    block: 'center'
                });
            }
        }
    }
}

/* ==========================================================================
   AJAX ASYNC OPERATIONS (FAVORITES, RECENT PLAYS, PLAYLISTS)
   ========================================================================== */

async function toggleFavoriteAjax(songId, heartElement) {
    try {
        const response = await fetch('/favorites/toggle', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: `songId=${songId}`
        });
        const data = await response.json();
        
        if (data.success) {
            // Toggle all matching hearts on the page
            document.querySelectorAll(`.fav-icon-btn[data-song-id="${songId}"] .heart-icon-mini`).forEach(heart => {
                if (data.isFavorite) {
                    heart.classList.add("favorited", "text-danger");
                } else {
                    heart.classList.remove("favorited", "text-danger");
                }
            });

            // Update main player heart if active
            if (currentSongIndex !== -1 && queue[currentSongIndex].id === songId) {
                if (data.isFavorite) {
                    DOM.favBtn.classList.add("active");
                } else {
                    DOM.favBtn.classList.remove("active");
                }
            }
            
            showToast(data.message, data.isFavorite ? "❤️" : "🤍");
        }
    } catch (error) {
        console.error('Error toggling favorite:', error);
    }
}

async function logRecentlyPlayed(songId) {
    try {
        await fetch(`/api/songs/${songId}/play`, {
            method: 'POST'
        });
        // We do not reload history list directly unless on Dashboard History tab, 
        // to prevent interrupting current navigation
    } catch (error) {
        console.error('Error logging recently played:', error);
    }
}

async function addSongToPlaylistAjax(playlistId, songId, playlistName) {
    try {
        const response = await fetch(`/playlists/${playlistId}/add-song`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: `songId=${songId}`
        });
        const data = await response.json();
        if (data.success) {
            showToast(`Added to playlist '${playlistName}'!`, "➕");
        } else {
            showToast(data.message, "⚠️");
        }
    } catch (error) {
        console.error('Error adding song to playlist:', error);
    }
}

/* ==========================================================================
   INTERACTIVE USER CONTROLS & SETUP (EVENT LISTENERS)
   ========================================================================== */

function setupEventListeners() {
    // Play/Pause
    if (DOM.playBtn) DOM.playBtn.addEventListener("click", togglePlay);

    // Prev/Next/Stop
    if (DOM.prevBtn) DOM.prevBtn.addEventListener("click", playPrev);
    if (DOM.nextBtn) DOM.nextBtn.addEventListener("click", () => playNext(false));
    if (DOM.stopBtn) DOM.stopBtn.addEventListener("click", stopAudio);

    // Mute
    if (DOM.volumeMuteBtn) DOM.volumeMuteBtn.addEventListener("click", toggleMute);

    // Shuffle Mode
    if (DOM.shuffleBtn) {
        DOM.shuffleBtn.addEventListener("click", () => {
            shuffleMode = !shuffleMode;
            localStorage.setItem("music-player-shuffle", shuffleMode);
            DOM.shuffleBtn.classList.toggle("active", shuffleMode);
            showToast(shuffleMode ? "Shuffle Mode On" : "Shuffle Mode Off", "🔀");
        });
    }

    // Repeat Mode cycle
    if (DOM.repeatBtn) {
        DOM.repeatBtn.addEventListener("click", () => {
            if (repeatMode === "none") {
                repeatMode = "all";
                showToast("Repeat All Queue", "🔁");
            } else if (repeatMode === "all") {
                repeatMode = "one";
                showToast("Repeat One Track", "🔂");
            } else {
                repeatMode = "none";
                showToast("Repeat Mode Off", "➡️");
            }
            localStorage.setItem("music-player-repeat", repeatMode);
            updateRepeatUI();
        });
    }

    // Player heart click
    if (DOM.favBtn) {
        DOM.favBtn.addEventListener("click", () => {
            if (currentSongIndex !== -1) {
                const song = queue[currentSongIndex];
                toggleFavoriteAjax(song.id, DOM.favBtn);
            }
        });
    }

    // Seek and Volume drags
    setupProgressDrag();
    setupVolumeDrag();

    // Native Audio Node events
    audio.addEventListener("timeupdate", () => {
        if (!isPlaying || isUsingSynth) return;
        updateProgressUI(audio.currentTime, audio.duration);
    });

    audio.addEventListener("ended", () => {
        playNext(true);
    });

    audio.addEventListener("waiting", showPlayerLoading);
    audio.addEventListener("playing", hidePlayerLoading);
    
    audio.addEventListener("error", (e) => {
        if (audio.src && !audio.src.endsWith("#")) {
            console.warn("Audio node error, loading Web Audio Synth fallback.");
            isUsingSynth = true;
            hidePlayerLoading();
            if (isPlaying) {
                synthPlayer.play(queue[currentSongIndex].bpm, queue[currentSongIndex].synthNotes, audio.currentTime || 0);
            }
        }
    });

    // Synth callbacks
    synthPlayer.timerCallback = (elapsed) => {
        updateProgressUI(elapsed, 30);
    };
    synthPlayer.endedCallback = () => {
        playNext(true);
    };

    // Client-side row song click triggers
    document.addEventListener("click", (e) => {
        // Track list row clicking
        const row = e.target.closest(".song-row-item");
        if (row && !e.target.closest(".fav-icon-btn") && !e.target.closest(".add-to-playlist-dropdown") && !e.target.closest(".remove-song-ajax")) {
            e.preventDefault();
            const songId = parseInt(row.getAttribute("data-song-id"));
            selectTrackByElement(songId);
        }

        // Mini list favoriting button trigger
        const miniFavBtn = e.target.closest(".fav-icon-btn");
        if (miniFavBtn) {
            e.preventDefault();
            const songId = parseInt(miniFavBtn.getAttribute("data-song-id"));
            toggleFavoriteAjax(songId, miniFavBtn);
        }

        // Add to playlist dropdown click triggers
        const addPBtn = e.target.closest(".add-song-to-p-btn");
        if (addPBtn) {
            e.preventDefault();
            const playlistId = addPBtn.getAttribute("data-playlist-id");
            const songId = addPBtn.getAttribute("data-song-id");
            const playlistName = addPBtn.textContent;
            addSongToPlaylistAjax(playlistId, songId, playlistName);
        }
    });

    // Play all queue triggers on subpages
    const playAllBtn = document.getElementById("playlist-play-all") || 
                       document.getElementById("favorites-play-all") || 
                       document.getElementById("album-play-all") || 
                       document.getElementById("artist-play-all");
    if (playAllBtn) {
        playAllBtn.addEventListener("click", () => {
            if (queue.length > 0) {
                loadSong(0, true);
                showToast("Playing entire queue", "▶️");
            }
        });
    }

    // Featured Hero banner click triggers (Carousel play buttons)
    document.addEventListener("click", (e) => {
        const playBtn = e.target.closest(".hero-play-album-btn");
        if (playBtn) {
            e.preventDefault();
            
            // Try playing specific song by ID first
            const songIdAttr = playBtn.getAttribute("data-song-id");
            if (songIdAttr) {
                const songId = parseInt(songIdAttr);
                const trackIndex = queue.findIndex(track => track.id === songId);
                if (trackIndex !== -1) {
                    loadSong(trackIndex, true);
                    showToast(`Playing: ${queue[trackIndex].title}`, "▶️");
                    return;
                }
            }

            // Fallback: search by album keyword
            const searchKey = playBtn.getAttribute("data-album-search");
            const albumIndex = queue.findIndex(track => track.album.toLowerCase().includes(searchKey));
            if (albumIndex !== -1) {
                loadSong(albumIndex, true);
                showToast(`Playing ${queue[albumIndex].album}!`, "▶️");
            } else if (queue.length > 0) {
                loadSong(0, true);
            }
        }
    });

    // Language Selection Click Handler
    document.addEventListener("click", (e) => {
        const langBtn = e.target.closest(".lang-select-btn");
        if (langBtn) {
            e.preventDefault();
            const lang = langBtn.getAttribute("data-lang");
            setLanguage(lang);
            const msg = lang === "te" ? "భాష తెలుగులోకి మార్చబడింది" : (lang === "hi" ? "भाषा हिंदी में बदली गई" : "Language changed to English");
            showToast(msg, "🌐");
        }
    });

    // Toggle lyrics blur/view
    if (DOM.toggleLyricsView) {
        DOM.toggleLyricsView.addEventListener("click", () => {
            isLyricsHidden = !isLyricsHidden;
            if (isLyricsHidden) {
                DOM.lyricsContainer.classList.add("hidden-lyrics");
                DOM.toggleLyricsView.textContent = TRANSLATIONS[currentLang]["lyrics_toggle_btn_show"];
                DOM.toggleLyricsView.setAttribute("data-i18n", "lyrics_toggle_btn_show");
                showToast("Lyrics Blurred");
            } else {
                DOM.lyricsContainer.classList.remove("hidden-lyrics");
                DOM.toggleLyricsView.textContent = TRANSLATIONS[currentLang]["lyrics_toggle_btn"];
                DOM.toggleLyricsView.setAttribute("data-i18n", "lyrics_toggle_btn");
                const activeLine = DOM.lyricsBody.querySelector(".lyric-line.active");
                if (activeLine) activeLine.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
        });
    }

    // Tab switcher
    document.querySelectorAll(".tab-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
            document.querySelectorAll(".tab-content").forEach(c => c.classList.remove("active"));
            
            btn.classList.add("active");
            const activeTab = btn.dataset.tab;
            document.getElementById(activeTab).classList.add("active");

            if (activeTab === "lyrics-tab" && activeLyricIndex !== -1) {
                setTimeout(() => {
                    const activeLine = DOM.lyricsBody.querySelector(".lyric-line.active");
                    if (activeLine) activeLine.scrollIntoView({ behavior: 'smooth', block: 'center' });
                }, 50);
            }
        });
    });

    // Theme switching
    if (DOM.themeToggle) {
        DOM.themeToggle.addEventListener("click", () => {
            const isDark = document.body.classList.contains("dark-theme");
            const nextTheme = isDark ? "light-theme" : "dark-theme";
            document.body.className = nextTheme;
            
            localStorage.setItem("music-player-theme", nextTheme);
            updateThemeUI(nextTheme);
            showToast(nextTheme === "dark-theme" ? "Dark Theme Enabled" : "Light Theme Enabled", nextTheme === "dark-theme" ? "🌙" : "☀️");
        });
    }

    // Keyboard navigation shortcuts
    document.addEventListener("keydown", (e) => {
        if (document.activeElement === DOM.searchInput || document.activeElement.tagName === "INPUT" || document.activeElement.tagName === "TEXTAREA") return;

        switch (e.key.toLowerCase()) {
            case " ": // Play/Pause
                e.preventDefault();
                togglePlay();
                break;
            case "arrowleft": // Prev
                e.preventDefault();
                playPrev();
                break;
            case "arrowright": // Next
                e.preventDefault();
                playNext();
                break;
            case "m": // Mute
                toggleMute();
                break;
            case "s": // Shuffle
                if (DOM.shuffleBtn) DOM.shuffleBtn.click();
                break;
            case "r": // Repeat
                if (DOM.repeatBtn) DOM.repeatBtn.click();
                break;
        }
    });
}

function updateRepeatUI() {
    if (!DOM.repeatBtn) return;
    DOM.repeatBtn.classList.remove("active");
    DOM.repeatBadge.classList.add("hidden");

    if (repeatMode === "all") {
        DOM.repeatBtn.classList.add("active");
        DOM.repeatBtn.querySelector("svg").innerHTML = `<polyline points="17 1 21 5 17 9"/><path d="M3 11V9a4 4 0 0 1 4-4h14"/><polyline points="7 23 3 19 7 15"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/>`;
    } else if (repeatMode === "one") {
        DOM.repeatBtn.classList.add("active");
        DOM.repeatBadge.classList.remove("hidden");
    } else {
        DOM.repeatBtn.querySelector("svg").innerHTML = `<polyline points="17 1 21 5 17 9"/><path d="M3 11V9a4 4 0 0 1 4-4h14"/><polyline points="7 23 3 19 7 15"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/>`;
    }
}

// Drag seeks
function setupProgressDrag() {
    if (!DOM.seekContainer) return;
    let isDragging = false;

    function handleSeekMove(e) {
        const rect = DOM.seekContainer.getBoundingClientRect();
        const clientX = e.touches ? e.touches[0].clientX : e.clientX;
        const percentage = Math.max(0, Math.min(1, (clientX - rect.left) / rect.width));
        
        DOM.seekFill.style.width = `${percentage * 100}%`;
        DOM.seekHandle.style.left = `${percentage * 100}%`;

        const duration = isUsingSynth ? 30 : (audio.duration || queue[currentSongIndex]?.durationSec || 165);
        DOM.currentTime.textContent = formatTime(percentage * duration);
        return percentage;
    }

    DOM.seekContainer.addEventListener("mousedown", (e) => {
        isDragging = true;
        const pct = handleSeekMove(e);
        
        function onMouseMove(moveEvent) {
            handleSeekMove(moveEvent);
        }
        
        function onMouseUp(upEvent) {
            if (isDragging) {
                const finalPct = handleSeekMove(upEvent);
                seekTo(finalPct);
                isDragging = false;
            }
            document.removeEventListener("mousemove", onMouseMove);
            document.removeEventListener("mouseup", onMouseUp);
        }
        
        document.addEventListener("mousemove", onMouseMove);
        document.addEventListener("mouseup", onMouseUp);
    });

    DOM.seekContainer.addEventListener("touchstart", (e) => {
        isDragging = true;
        handleSeekMove(e);
        
        function onTouchMove(moveEvent) {
            handleSeekMove(moveEvent);
        }
        
        function onTouchEnd() {
            if (isDragging) {
                const pct = parseFloat(DOM.seekFill.style.width) / 100;
                seekTo(pct);
                isDragging = false;
            }
            document.removeEventListener("touchmove", onTouchMove);
            document.removeEventListener("touchend", onTouchEnd);
        }
        
        document.addEventListener("touchmove", onTouchMove);
        document.addEventListener("touchend", onTouchEnd);
    });
}

// Volume slider dragging
function setupVolumeDrag() {
    if (!DOM.volumeContainer) return;
    let isDragging = false;

    function handleVolumeMove(e) {
        const rect = DOM.volumeContainer.getBoundingClientRect();
        const clientX = e.touches ? e.touches[0].clientX : e.clientX;
        const val = Math.max(0, Math.min(1, (clientX - rect.left) / rect.width));
        updateVolume(val);
    }

    DOM.volumeContainer.addEventListener("mousedown", (e) => {
        isDragging = true;
        handleVolumeMove(e);
        
        function onMouseMove(moveEvent) {
            handleVolumeMove(moveEvent);
        }
        
        function onMouseUp() {
            isDragging = false;
            document.removeEventListener("mousemove", onMouseMove);
            document.removeEventListener("mouseup", onMouseUp);
        }
        
        document.addEventListener("mousemove", onMouseMove);
        document.addEventListener("mouseup", onMouseUp);
    });

    DOM.volumeContainer.addEventListener("touchstart", (e) => {
        isDragging = true;
        handleVolumeMove(e);
        
        function onTouchMove(moveEvent) {
            handleVolumeMove(moveEvent);
        }
        
        function onTouchEnd() {
            isDragging = false;
            document.removeEventListener("touchmove", onTouchMove);
            document.removeEventListener("touchend", onTouchEnd);
        }
        
        document.addEventListener("touchmove", onTouchMove);
        document.addEventListener("touchend", onTouchEnd);
    });
}

function showPlayerLoading() {
    if (DOM.playerLoading) DOM.playerLoading.classList.remove("hidden");
}

function hidePlayerLoading() {
    if (DOM.playerLoading) DOM.playerLoading.classList.add("hidden");
}

function hideInitialSpinner() {
    if (DOM.loadingOverlay) DOM.loadingOverlay.classList.add("hidden");
}

/* ==========================================================================
   DYNAMIC 3D TILT ENGINE
   ========================================================================== */

function init3DTilt() {
    const cards = document.querySelectorAll(".tilt-3d");
    cards.forEach(card => {
        card.addEventListener("mousemove", (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            // Calculate normalized values (-1 to 1)
            const xc = ((x - rect.width / 2) / (rect.width / 2)) * 8; // max 8 degrees tilt
            const yc = -((y - rect.height / 2) / (rect.height / 2)) * 8;
            
            card.style.transform = `perspective(1000px) rotateX(${yc}deg) rotateY(${xc}deg) scale3d(1.01, 1.01, 1.01)`;
        });
        
        card.addEventListener("mouseleave", () => {
            card.style.transform = `perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)`;
            card.style.transition = "transform 0.4s cubic-bezier(0.25, 1, 0.5, 1)";
        });
        
        card.addEventListener("mouseenter", () => {
            card.style.transition = "none";
        });
    });
}

/* ==========================================================================
   APPLICATION ENTRYPOINT
   ========================================================================== */

window.addEventListener("DOMContentLoaded", () => {
    scanPageForSongs();
    initLocalStorage();
    setupEventListeners();
    init3DTilt();
    
    // Load last song index cached or default first song
    if (queue.length > 0) {
        if (currentSongIndex === -1 || currentSongIndex >= queue.length) {
            currentSongIndex = 0;
        }
        loadSong(currentSongIndex, false);
    }
    
    // Hide initial loading screen after a short delay
    setTimeout(hideInitialSpinner, 600);
});
