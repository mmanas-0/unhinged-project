# Data schema

Every record in the project follows one of these shapes. The pipeline and the app both use them, so keep them in sync.

## Slang entry
- term (string): the slang word or phrase
- meaning (string): short plain-English meaning
- example (string, optional): a sample usage
- source (string): where this came from (must match a row in sources.md)
- license (string): license of the source
- date_checked (YYYY-MM-DD): when a human last verified it

## Story or comment
- id (string)
- text (string): cleaned text, no usernames
- theme (string, optional): cluster label from Stage 1
- keywords (list of strings)
- sarcasm_score (float 0 to 1, optional): filled in by Stage 2
- source (string)
- license (string)
- content_flag (string or null): set by the safety filter

## Engine output (returned to the decoder and extension)
- explanation (string)
- sarcasm_guess (string): "likely sarcastic" / "likely sincere" / "unclear"
- confidence (float 0 to 1)
- meme_reference (string or null)
- notes (list of strings): bracketed uncertainty messages, e.g. "[not sure: low confidence]"
