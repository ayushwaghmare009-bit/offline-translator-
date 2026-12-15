"""Quick check that the model works."""
from translator import Translator

translator = Translator()
for sample in ["मेरो नाम राम हो। म विद्यार्थी हुँ।", "මගේ නම කමල්. මම ශිෂ්‍යයෙක්."]:
    english, language = translator.translate(sample)
    print(f"[{language}] {sample}\n -> {english}\n")