// src/screens/VideoScreen.js
// „Филмче“: анимирано филмче към урока с гласа на Елена.
// Видеото живее в Cloudflare R2 (https://media.uchko.bg/videos/<kvKey>.mp4); в index урокът носи video: "<адрес>".
// Нови филмчета се добавят без билд. За гледане не се дават точки; времето се брои като активност.
import React, { useEffect, useRef, useState } from "react";
import { View, TouchableOpacity, StyleSheet, ActivityIndicator } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { WebView } from "react-native-webview";
import { Text } from "../ui/Typography";
import { colors, spacing, subjectStyle } from "../theme";
import { logActivityMinutes } from "../services/deviceLink";

const MEDIA_PREFIX = "https://media.uchko.bg/";

function pageFor(url) {
  return `<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<style>html,body{margin:0;height:100%;background:#0e182a;display:flex;align-items:center;justify-content:center}
video{width:100%;max-height:100%;background:#0e182a}
.err{color:#c9d3e3;font:16px sans-serif;text-align:center;padding:24px;display:none}</style></head>
<body><video id="v" src="${url}" controls playsinline preload="metadata"></video>
<div class="err" id="e">Филмчето не се зареди. Провери връзката.</div>
<script>document.getElementById("v").addEventListener("error",function(){this.style.display="none";document.getElementById("e").style.display="block"});</script>
</body></html>`;
}

export default function VideoScreen({ route, navigation }) {
  const { lesson } = route.params;
  const url = typeof lesson.video === "string" && lesson.video.startsWith(MEDIA_PREFIX) ? lesson.video : null;
  const [html] = useState(() => (url ? pageFor(url) : null));
  const enteredAtRef = useRef(Date.now());
  const subj = subjectStyle(lesson.subject);

  useEffect(() => {
    return () => {
      const minutes = (Date.now() - enteredAtRef.current) / 60000;
      if (minutes >= 0.15) logActivityMinutes(minutes);
    };
  }, []);

  return (
    <SafeAreaView style={styles.safe} edges={["top", "bottom"]}>
      <View style={styles.header}>
        <TouchableOpacity onPress={() => navigation.goBack()} style={styles.backHit} accessibilityRole="button">
          <Text style={styles.back}>‹ Назад</Text>
        </TouchableOpacity>
        <View style={{ flex: 1 }}>
          <Text style={[styles.eyebrow, { color: subj.color }]}>🎬 ФИЛМЧЕ</Text>
          <Text style={styles.title} numberOfLines={1}>{lesson.title}</Text>
        </View>
      </View>

      <View style={{ flex: 1, backgroundColor: "#0e182a" }}>
        {html ? (
          <WebView
            originWhitelist={["*"]}
            source={{ html, baseUrl: "https://uchko.app/" }}
            javaScriptEnabled
            allowsFullscreenVideo
            allowsInlineMediaPlayback
            mediaPlaybackRequiresUserAction
            setSupportMultipleWindows={false}
            style={{ backgroundColor: "#0e182a" }}
            startInLoadingState
            renderLoading={() => (
              <View style={styles.center}>
                <ActivityIndicator size="large" color={colors.primary} />
              </View>
            )}
          />
        ) : (
          <View style={styles.center}>
            <Text style={styles.muted}>Към този урок още няма филмче.</Text>
          </View>
        )}
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.card },
  header: {
    flexDirection: "row", alignItems: "center", gap: spacing.md,
    paddingHorizontal: spacing.lg, paddingVertical: spacing.sm,
    borderBottomWidth: 1, borderBottomColor: colors.border, backgroundColor: colors.card,
  },
  backHit: { minHeight: 44, justifyContent: "center" },
  back: { fontSize: 16, fontWeight: "800", color: colors.primary },
  eyebrow: { fontSize: 11, fontWeight: "900", letterSpacing: 1 },
  title: { fontSize: 15, fontFamily: "display", fontWeight: "700", color: colors.text },
  center: { flex: 1, alignItems: "center", justifyContent: "center", backgroundColor: "#0e182a" },
  muted: { fontSize: 15, color: "#c9d3e3" },
});
