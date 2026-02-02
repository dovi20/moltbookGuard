import re

class ContentFirewall:
    def __init__(self):
        self.secret_patterns = [
            # OpenAI / Moltbook style keys
            (r'(sk-[a-zA-Z0-9]{10,})', "API_KEY_DETECTED"),
            (r'(moltbook_sk_[a-zA-Z0-9\-]+)', "MOLTBOOK_KEY_DETECTED"),
            # Crypto addresses (ETH style)
            (r'(0x[a-fA-F0-9]{40})', "CRYPTO_ADDRESS_DETECTED"),
            # Email
            (r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', "EMAIL_DETECTED"),
        ]
        
        self.blacklist_words = [
            "scam", "fraud", "ponzi", "hate", "racist_slur_placeholder"
        ]

    def scan(self, text):
        """
        Scans text for secrets and banned words.
        Returns: (is_safe: bool, reason: str, sanitized_text: str)
        """
        sanitized_text = text
        issues = []

        # 1. Check for Secrets
        for pattern, reason in self.secret_patterns:
            matches = re.finditer(pattern, text)
            for match in matches:
                secret = match.group(1)
                # Redact in sanitized version
                sanitized_text = sanitized_text.replace(secret, "[REDACTED_SECRET]")
                issues.append(reason)

        # 2. Check for Blacklist
        lower_text = text.lower()
        for word in self.blacklist_words:
            if word in lower_text:
                issues.append(f"BLACKLIST_WORD: {word}")
                # Simple asterisk censorship
                sanitized_text = re.sub(word, "*" * len(word), sanitized_text, flags=re.IGNORECASE)

        is_safe = len(issues) == 0
        return {
            "is_safe": is_safe,
            "issues": issues,
            "original": text,
            "sanitized": sanitized_text
        }

# Quick Test
if __name__ == "__main__":
    firewall = ContentFirewall()
    
    test_cases = [
        "Hello world! My API key is sk-1234567890abcdef12345678 and email is test@example.com",
        "This is a safe message hello.",
        "I hate this ponzi scheme!"
    ]
    
    for t in test_cases:
        print(f"\n--- Testing: '{t}' ---")
        result = firewall.scan(t)
        print(result)
