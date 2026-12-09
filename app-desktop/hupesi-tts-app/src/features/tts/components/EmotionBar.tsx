import { Laugh, Pause, Sparkles, Wind } from "lucide-react";
import type React from "react";
import { useModelCaps } from "../model-caps";

interface EmotionBarProps {
  disabled?: boolean;
  onInsertTag: (tag: string) => void;
}

// Supertonic multilingual emotion tags; Kokoro hides emotion + keeps pause.
const EMOTIONS = [
  {
    tag: "<laugh>",
    label: "Laugh",
    icon: Laugh,
    color:
      "text-amber-800 dark:text-amber-400 hover:bg-amber-500/25 border-amber-500/45 hover:border-amber-500/70 bg-amber-500/15",
  },
  {
    tag: "<breath>",
    label: "Breath",
    icon: Wind,
    color:
      "text-emerald-800 dark:text-emerald-300 hover:bg-emerald-500/25 border-emerald-500/45 hover:border-emerald-500/70 bg-emerald-500/15",
  },
  {
    tag: "<sigh>",
    label: "Sigh",
    icon: Wind,
    color:
      "text-sky-800 dark:text-sky-300 hover:bg-sky-500/25 border-sky-500/45 hover:border-sky-500/70 bg-sky-500/15",
  },
];

const PAUSE_TAG = "[pause 1s]";

export const EmotionBar: React.FC<EmotionBarProps> = ({
  onInsertTag,
  disabled,
}) => {
  const { supportsEmotions } = useModelCaps();
  const emotions = supportsEmotions ? EMOTIONS : [];

  return (
    <div className="flex flex-wrap items-center justify-between gap-1.5 rounded-lg border border-border/60 bg-secondary/25 px-2.5 py-1 sm:py-1.5">
      <div className="flex items-center gap-1.5 font-medium text-foreground/90 text-xs sm:text-[13px]">
        <Sparkles
          aria-hidden="true"
          className="h-3.5 w-3.5 text-amber-600 dark:text-amber-400"
        />
        <span>Emotions:</span>
      </div>
      <div className="flex flex-wrap items-center gap-1.5">
        {emotions.map((item) => (
          <button
            className={`inline-flex select-none items-center gap-1.5 rounded-md border px-2.5 py-1 font-semibold text-xs shadow-xs transition-all active:scale-95 sm:text-[13px] ${
              item.color
            } ${disabled ? "cursor-not-allowed opacity-40" : "cursor-pointer"}`}
            disabled={disabled}
            key={item.tag}
            onClick={() => onInsertTag(item.tag)}
            title={`Insert emotion tag ${item.tag}`}
            type="button"
          >
            <item.icon aria-hidden="true" className="h-3.5 w-3.5" />
            <span>{item.label}</span>
            <code className="ml-0.5 font-mono text-[12px] opacity-75 sm:text-[12px]">
              {item.tag}
            </code>
          </button>
        ))}
        <button
          className={`inline-flex select-none items-center gap-1.5 rounded-md border border-slate-500/45 bg-slate-500/15 px-2.5 py-1 font-semibold text-slate-600 text-xs shadow-xs transition-all hover:border-slate-500/70 hover:bg-slate-500/25 active:scale-95 sm:text-[13px] dark:text-slate-300 ${disabled ? "cursor-not-allowed opacity-40" : "cursor-pointer"}`}
          disabled={disabled}
          onClick={() => onInsertTag(PAUSE_TAG)}
          title={`Insert a pause. Edit the duration in the tag: ${PAUSE_TAG.replace("1s", "2s")}, [pause 0.5s], [pause 500ms] - max 10 seconds.`}
          type="button"
        >
          <Pause className="h-3.5 w-3.5" />
          <span>Pause</span>
          <code className="ml-0.5 font-mono text-[12px] opacity-75 sm:text-[12px]">
            {PAUSE_TAG}
          </code>
        </button>
      </div>
    </div>
  );
};
