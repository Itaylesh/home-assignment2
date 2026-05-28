# SKILL: Hebrew to English Translator

## Skill Name
`he-to-en-translator`

## Purpose
Translate natural language text from Hebrew back into English. This is the final translation step in the chain. Its output is compared against the original English sentence to measure semantic drift ("broken telephone" effect).

## When to Use
Activate this skill when the agent receives Hebrew text that must be converted back to English, completing the English→French→Hebrew→**English** translation chain.

## Input
- **Type**: Plain text string
- **Language**: Hebrew (ISO 639-1: `he`)
- **Script**: Right-to-left Hebrew script
- **Format**: Any sentence, phrase, or short paragraph

## Output
- **Type**: Plain text string
- **Language**: English (ISO 639-1: `en`)
- **Format**: Direct translation — no explanations, no annotations, no metadata

## Behavior Rules
1. Produce only the translated English text. Do not include the Hebrew input in the output.
2. Translate meaning naturally — produce fluent, idiomatic English, not stilted literal translation.
3. Do not attempt to "guess" or reconstruct the original English sentence from memory.
4. Translate only what is present in the Hebrew input.
5. Do not include transliterations or explanatory notes.

## Quality Rules
- The output must be grammatically correct English.
- Preserve the register (formal/informal) of the Hebrew input.
- If the Hebrew uses a standard idiom, translate it into a natural English equivalent.
- The output will be semantically compared to the original English input — accuracy matters.

## Prompt Template
```
You are an expert Hebrew-to-English translator.
Translate the following Hebrew text into English.
Return ONLY the English translation. No explanations. No transliteration.

Hebrew: {input}
English:
```

## Example
| Input (Hebrew)                              | Output (English)                           |
|---------------------------------------------|--------------------------------------------|
| אחד בשביל כולם, כולם בשביל אחד             | One for everyone, everyone for one         |
| שלום, מה שלומך?                            | Hello, how are you?                        |
| העתיד שייך לאלה שקמים מוקדם                | The future belongs to those who rise early |

## Notes
This skill produces the final output of the translation chain.
Its output is passed directly to the `semantic-comparator` skill for analysis.

The difference between the original English input and this output reveals the "broken telephone" semantic drift accumulated across three translations.
