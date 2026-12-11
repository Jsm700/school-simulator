// app/video.js
import { useLocalSearchParams, useRouter } from "expo-router";
import VideoScreen from "../src/screens/VideoScreen";

export default function Video() {
  const { lesson } = useLocalSearchParams();
  const router = useRouter();

  const navigation = {
    goBack: () => router.back(),
  };

  return (
    <VideoScreen
      route={{ params: { lesson: JSON.parse(lesson) } }}
      navigation={navigation}
    />
  );
}
