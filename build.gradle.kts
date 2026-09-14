plugins {
    kotlin("jvm") version "2.3.20"
}

version = "0.1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

kotlin {
    jvmToolchain(25)
}
