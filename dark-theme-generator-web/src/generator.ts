import { THEMES, CATEGORY_TAGS } from "./themes";

// Define the shape of our individual theme item
export interface ThemeItem {
    text: string;
    tags: string[];
    moral: number;
}

// -----------------------------
// LOGIC PORTED FROM PYTHON
// -----------------------------

const filterByTags = (options: ThemeItem[], requiredTags: string[] | null): ThemeItem[] => {
    if (!requiredTags || requiredTags.length === 0) {
        return options;
    }

    const filtered = options.filter(item =>
        requiredTags.some(tag => item.tags.includes(tag))
    );

    return filtered.length > 0 ? filtered : options;
};

const calculateWeight = (itemMoral: number, targetMoral: number, sigma: number = 1.0): number => {
    // Standard normal distribution weighting centered around target_moral
    // We use exp(-0.5 * ((x - mu) / sigma)^2). With sigma=1.0, 
    // a distance of 0 -> weight=1.0, distance of 1 -> weight=0.606, distance of 2 -> weight=0.135
    // Add a small base value so nothing is absolutely impossible (0.01)
    const weight = Math.exp(-0.5 * Math.pow((itemMoral - targetMoral) / sigma, 2));
    return Math.max(0.01, weight);
};

// Replicate Python's random.choices with weights
const randomChoicesWithWeight = (options: ThemeItem[], weights: number[]): ThemeItem => {
    const totalWeight = weights.reduce((acc, val) => acc + val, 0);
    let randomNum = Math.random() * totalWeight;

    for (let i = 0; i < options.length; i++) {
        if (randomNum < weights[i]) {
            return options[i];
        }
        randomNum -= weights[i];
    }

    // Fallback in case floating point weirdness happens
    return options[options.length - 1];
};

const selectWithWeight = (category: keyof typeof THEMES, requiredTags: string[] | null, targetMoral: number): ThemeItem => {
    const options = filterByTags(THEMES[category], requiredTags);
    const weights = options.map(item => calculateWeight(item.moral, targetMoral));
    return randomChoicesWithWeight(options, weights);
};

export interface Biases {
    power_structure: string;
    relationship_dynamic: string;
    moral_decay: string;
    setting_modifier: string;
}

export const generatePrompt = (biases: Biases, targetMoral: number): string => {
    // If the user selects something specific, use those tags.
    // If "Completely Random" is selected, we cascade tags from the previous part to maintain coherence.

    const pTags = CATEGORY_TAGS[biases.power_structure];
    const power = selectWithWeight("power_structure", pTags, targetMoral);

    let dTags = CATEGORY_TAGS[biases.relationship_dynamic];
    if (!dTags) {
        dTags = power.tags;
    }
    const dynamic = selectWithWeight("relationship_dynamic", dTags, targetMoral);

    let mTags = CATEGORY_TAGS[biases.moral_decay];
    if (!mTags) {
        mTags = [...power.tags, ...dynamic.tags];
    }
    const decay = selectWithWeight("moral_decay", mTags, targetMoral);

    let sTags = CATEGORY_TAGS[biases.setting_modifier];
    if (!sTags) {
        sTags = power.tags;
    }
    const setting = selectWithWeight("setting_modifier", sTags, targetMoral);

    return `Write a psychologically driven novel centered on a ${power.text}. The core relationship involves a ${dynamic.text}. The emotional spine of the story should explore ${decay.text}. The story is ${setting.text}. Characters are motivated by complex desires. Focus on tension, layered ambitions, and strategic intimacy. Crucially, this work is unapologetically smut. It must be relentlessly mature, adult, and raw. While themes need not always be brutally dark, the narrative must absolutely always be fascinating, unsettling, weird, mind-bending, shocking, life-changing, or highly unusual. Ensure strict continuity and consistency of plot and characters throughout. Produce full, rich, and highly detailed works of prose. Do not truncate or summarize; write with absolute disregard for preserving context window tokens. If a novel is required, a full novel must be produced.`;
};
