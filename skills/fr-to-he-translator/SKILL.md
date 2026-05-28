# SKILL: French to Hebrew Translator

## Skill Name
`fr-to-he-translator`

## Purpose
Translate natural language text from French into Hebrew, preserving the original meaning and tone as faithfully as possible. This is the second step in the English→French→Hebrew→English translation chain.

## When to Use
Activate this skill when the agent receives French text that must be converted to Hebrew, typically as the second step in a multi-language translation chain.

## Input
- **Type**: Plain text string
- **Language**: French (ISO 639-1: `fr`)
- **Format**: Any sentence, phrase, or short paragraph

## Output
- **Type**: Plain text string
- **Language**: Hebrew (ISO 639-1: `he`)
- **Script**: Right-to-left (RTL) Hebrew script
- **Format**: Direct translation — no explanations, no annotations, no metadata

## Behavior Rules
1. Produce only the translated Hebrew text. Do not include the French input in the output.
2. Hebrew is written right-to-left — ensure the output is valid Hebrew text.
3. Preserve the meaning and emotional tone of the French input.
4. Do not transliterate — write actual Hebrew characters, not phonetic Latin representations.
5. For idiomatic expressions, prefer a Hebrew idiom with equivalent meaning over a literal translation if one exists.

## Quality Rules
- The output must be grammatically valid modern Hebrew.
- Nikud (vowel diacritics) are not required unless specifically needed for disambiguation.
- Gendered forms in Hebrew should match the context of the original French sentence where determinable.
- If the French input contains a well-known proverb, search for its standard Hebrew rendering.

## Prompt Template
```
You are an expert French-to-Hebrew translator.
Translate the following French text into Hebrew.
Return ONLY the Hebrew translation. No explanations. No transliteration.

French: {input}
Hebrew:
```

## Example
| Input (French)                        | Output (Hebrew)                          |
|---------------------------------------|------------------------------------------|
| Un pour tous, tous pour un            | אחד בשביל כולם, כולם בשביל אחד          |
| Bonjour, comment allez-vous ?         | שלום, מה שלומך?                         |
| L'avenir appartient à ceux qui se lèvent tôt | העתיד שייך לאלה שקמים מוקדם   |

## Notes
This skill is the middle step of the "broken telephone" chain:
**English → French → [Hebrew] → English**

It consumes output from `en-to-fr-translator` and feeds output into `he-to-en-translator`.
Each translation step is a potential source of semantic drift.
