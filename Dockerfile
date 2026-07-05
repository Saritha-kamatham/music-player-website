# Stage 1: Build the application
FROM maven:3.9.6-eclipse-temurin-21-alpine AS build
WORKDIR /app

# Copy pom.xml to cache dependencies
COPY pom.xml .
RUN mvn dependency:go-offline -B

# Copy source code and package application
COPY src ./src
RUN mvn clean package -DskipTests

# Stage 2: Lightweight JRE runtime container
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app

# Copy the built JAR from compile stage
COPY --from=build /app/target/musicplayer-0.0.1-SNAPSHOT.jar app.jar

# Expose server port
EXPOSE 8080

# Run JVM application
ENTRYPOINT ["java", "-jar", "app.jar"]
