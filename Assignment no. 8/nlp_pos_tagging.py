"""
NLP Problem 1: POS (Part-of-Speech) Tagging
Identify the part of speech for each word in a sentence
"""

import re
from collections import defaultdict
import time

class POSTagger:
    """Part-of-Speech Tagger using rule-based and statistical methods"""
    
    def __init__(self):
        """Initialize POS tagger with grammar rules and lexicon"""
        self.lexicon = self.build_lexicon()
        self.rules = self.build_rules()
        
    def build_lexicon(self) -> dict:
        """Build initial lexicon with common word-tag mappings"""
        lexicon = {
            # Pronouns
            'i': 'PRP', 'you': 'PRP', 'he': 'PRP', 'she': 'PRP', 'it': 'PRP',
            'we': 'PRP', 'they': 'PRP', 'me': 'PRP', 'him': 'PRP', 'her': 'PRP',
            'us': 'PRP', 'them': 'PRP',
            
            # Articles
            'a': 'DT', 'an': 'DT', 'the': 'DT', 'this': 'DT', 'that': 'DT',
            'these': 'DT', 'those': 'DT',
            
            # Verbs
            'is': 'VBZ', 'are': 'VBP', 'am': 'VBP', 'was': 'VBD', 'were': 'VBD',
            'be': 'VB', 'been': 'VBN', 'being': 'VBG',
            'have': 'VB', 'has': 'VBZ', 'had': 'VBD',
            'do': 'VB', 'does': 'VBZ', 'did': 'VBD',
            'go': 'VB', 'goes': 'VBZ', 'went': 'VBD', 'gone': 'VBN', 'going': 'VBG',
            'run': 'VB', 'runs': 'VBZ', 'ran': 'VBD', 'running': 'VBG',
            'walk': 'VB', 'walks': 'VBZ', 'walked': 'VBD', 'walking': 'VBG',
            'talk': 'VB', 'talks': 'VBZ', 'talked': 'VBD', 'talking': 'VBG',
            'eat': 'VB', 'eats': 'VBZ', 'ate': 'VBD', 'eating': 'VBG',
            'play': 'VB', 'plays': 'VBZ', 'played': 'VBD', 'playing': 'VBG',
            
            # Nouns\n            'dog': 'NN', 'cat': 'NN', 'book': 'NN', 'house': 'NN',\n            'person': 'NN', 'man': 'NN', 'woman': 'NN', 'child': 'NN',\n            'apple': 'NN', 'orange': 'NN', 'car': 'NN', 'tree': 'NN',\n            'dogs': 'NNS', 'cats': 'NNS', 'books': 'NNS', 'houses': 'NNS',\n            'people': 'NNS', 'men': 'NNS', 'women': 'NNS', 'children': 'NNS',\n            'apples': 'NNS', 'oranges': 'NNS', 'cars': 'NNS', 'trees': 'NNS',\n            'john': 'NNP', 'mary': 'NNP', 'london': 'NNP', 'paris': 'NNP',\n            \n            # Adjectives\n            'big': 'JJ', 'small': 'JJ', 'good': 'JJ', 'bad': 'JJ',\n            'happy': 'JJ', 'sad': 'JJ', 'beautiful': 'JJ', 'ugly': 'JJ',\n            'red': 'JJ', 'blue': 'JJ', 'green': 'JJ', 'yellow': 'JJ',\n            'bigger': 'JJR', 'smaller': 'JJR', 'better': 'JJR', 'worse': 'JJR',\n            'biggest': 'JJS', 'smallest': 'JJS', 'best': 'JJS', 'worst': 'JJS',\n            \n            # Adverbs\n            'quickly': 'RB', 'slowly': 'RB', 'well': 'RB', 'badly': 'RB',\n            'very': 'RB', 'not': 'RB', 'never': 'RB', 'always': 'RB',\n            'here': 'RB', 'there': 'RB', 'now': 'RB', 'then': 'RB',\n            \n            # Prepositions\n            'in': 'IN', 'on': 'IN', 'at': 'IN', 'to': 'IN', 'from': 'IN',\n            'for': 'IN', 'with': 'IN', 'by': 'IN', 'of': 'IN', 'about': 'IN',\n            'as': 'IN', 'into': 'IN', 'during': 'IN', 'before': 'IN', 'after': 'IN',\n            \n            # Conjunctions\n            'and': 'CC', 'but': 'CC', 'or': 'CC', 'because': 'CC',\n            'if': 'IN', 'while': 'IN', 'when': 'IN',\n            \n            # Punctuation (handled separately)\n            '.': '.', ',': ',', '!': '.', '?': '.', ';': ':', ':': ':',\n            '(': '-LRB-', ')': '-RRB-', '\"': '\"', \"'\": \"'\" ,\n        }\n        return lexicon\n    \n    def build_rules(self) -> list:\n        \"\"\"Build morphological and contextual rules\"\"\"\n        rules = [\n            # Suffix rules\n            (r'.*ing$', 'VBG'),      # -ing → Verb Gerund\n            (r'.*ed$', 'VBD'),       # -ed → Verb Past Tense\n            (r'.*ly$', 'RB'),        # -ly → Adverb\n            (r'.*tion$', 'NN'),      # -tion → Noun\n            (r'.*ous$', 'JJ'),       # -ous → Adjective\n            (r'.*ness$', 'NN'),      # -ness → Noun\n            (r'.*ful$', 'JJ'),       # -ful → Adjective\n            (r'.*able$', 'JJ'),      # -able → Adjective\n            (r'.*s$', 'NNS'),        # -s → Plural Noun\n            (r'.*y$', 'JJ'),         # -y → Adjective\n        ]\n        return rules\n    \n    def apply_rules(self, word: str) -> str:\n        \"\"\"Apply morphological rules to guess POS\"\"\"\n        word_lower = word.lower()\n        \n        # Check lexicon first\n        if word_lower in self.lexicon:\n            return self.lexicon[word_lower]\n        \n        # Apply morphological rules\n        for pattern, tag in self.rules:\n            if re.match(pattern, word_lower):\n                return tag\n        \n        # Default to noun if unknown\n        return 'NN'\n    \n    def apply_contextual_rules(self, tokens: list, tags: list, idx: int) -> str:\n        \"\"\"Apply contextual rules based on surrounding words\"\"\"\n        tag = tags[idx]\n        \n        # If preceded by DT (article), likely a noun\n        if idx > 0 and tags[idx-1] == 'DT':\n            if tag in ['NN', 'JJ', 'NNP']:\n                return tag\n        \n        # If preceded by noun, likely a verb or adjective\n        if idx > 0 and tags[idx-1] in ['NN', 'NNS', 'NNP']:\n            if tag == 'NN':\n                return 'VB'  # Could be verb\n        \n        # Capitalize first word likely to be noun or verb\n        if idx == 0 and tokens[idx][0].isupper():\n            if tag == 'NN':\n                return 'NNP'  # Proper noun\n        \n        return tag\n    \n    def tag(self, sentence: str) -> list:\n        \"\"\"Tag a sentence with POS tags\"\"\"\n        # Tokenize\n        tokens = re.findall(r\"\\b\\w+\\b|[.!?,;:\\(\\)]\", sentence)\n        \n        # Get initial tags\n        tags = [self.apply_rules(token) for token in tokens]\n        \n        # Apply contextual rules\n        for i in range(len(tokens)):\n            tags[i] = self.apply_contextual_rules(tokens, tags, i)\n        \n        return list(zip(tokens, tags))\n    \n    def print_results(self, sentence: str, tagged: list):\n        \"\"\"Print tagging results in formatted way\"\"\"\n        print(f\"Sentence: {sentence}\")\n        print(f\"\\nTagged Output:\")\n        print(f\"{'Word':<15} {'POS Tag':<10}\")\n        print(\"-\" * 25)\n        for word, tag in tagged:\n            print(f\"{word:<15} {tag:<10}\")\n        print()\n\n\ndef main():\n    \"\"\"Test POS tagger\"\"\"\n    print(\"=\"*60)\n    print(\"NLP - PART OF SPEECH (POS) TAGGING\")\n    print(\"=\"*60)\n    \n    tagger = POSTagger()\n    \n    test_sentences = [\n        \"The quick brown fox jumps over the lazy dog.\",\n        \"She is playing in the park.\",\n        \"John and Mary are running quickly.\",\n        \"The beautiful house has big red doors.\",\n        \"Yesterday I walked to the store and bought some apples.\"\n    ]\n    \n    for i, sentence in enumerate(test_sentences, 1):\n        print(f\"\\n--- Test Case {i} ---\\n\")\n        tagged = tagger.tag(sentence)\n        tagger.print_results(sentence, tagged)\n\n\nif __name__ == \"__main__\":\n    main()\n