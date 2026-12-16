// app/podrobno.js — „Подробно решение“ (същият екран като песента, kind: "steps")
import { useLocalSearchParams, useRouter } from "expo-router";
import SongScreen from "../src/screens/SongScreen";

export default function Podrobno() {
  const { lesson } = useLocalSearchParams();
  const router = useRouter();

  const navigation = {
    goBack: () => router.back(),
  };

  return (
    <SongScreen
      route={{ params: { lesson: JSON.parse(lesson), kind: "steps" } }}
      navigation={navigation}
    />
  );
}
