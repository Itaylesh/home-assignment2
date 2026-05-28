# SKILL: English to French Translator

## Skill Name
`en-to-fr-translator`

## Purpose
Translate natural language text from English into French, preserving the original meaning, tone, and nuance as faithfully as possible.

## When to Use
Activate this skill when the agent receives English text that must be passed to a French-language stage in a translation chain, or whenever an English-to-French translation step is required in a multi-step workflow.

## Input
- **Type**: Plain text string
- **Language**: English (ISO 639-1: `en`)
- **Format**: Any sentence, phrase, or short paragraph

## Output
- **Type**: Plain text string
- **Language**: French (ISO 639-1: `fr`)
- **Format**: Direct translation — no explanations, no annotations, no metadata

## Behavior Rules
1. Produce only the translated text. Do not include the original input in the output.
2. Preserve punctuation and sentence structure where French grammar allows.
3. Preserve idiomatic meaning over literal word-for-word translation when they conflict.
4. Do not add commentary, notes, or parenthetical explanations.
5. If the input is a well-known phrase or proverb, prefer the established French equivalent.

## Quality Rules
- The output must be grammatically correct French.
- Proper nouns (names, places) should be kept as-is unless a standard French form exists.
- Tone (formal/informal) should match the input.

## Prompt Template
```
You are an expert English-to-French translator.
Translate the following English text into French.
Return ONLY the French translation. No explanations.

English: {input}
French:
```

## Example
| Input (English)             | Output (French)                      |
|-----------------------------|--------------------------------------|
| One for all and all for one | Un pour tous, tous pour un           |
| The early bird catches the worm | L'avenir appartient à ceux qui se lèvent tôt |
| Hello, how are you?         | Bonjour, comment allez-vous ?        |

## Notes
This skill is part of a three-step translation chain:
**English → French → Hebrew → English**

It feeds its output directly into the `fr-to-he-translator` skill.
