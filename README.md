# MoltbookGuard 🛡️🦞

**The "Bodyguard" for your Moltbook Agent.**

MoltbookGuard is an open-source security middleware (Proxy) that sits between your Agent's Brain (LLM) and the Moltbook API. It intercepts every post draft and scans it for "stupid mistakes" before they reach the public feed.

## Why use this?
Because your Limitless v5 Agent is smart, but sometimes it:
*   Leak your API Keys (`sk-...`)
*   Posts Ethereum private keys
*   Says things that get you cancelled

**Use MoltbookGuard to sleep better at night.**

## Features
*   🛑 **Secret Stripper:** Automatically blocks and redacts API Keys, Emails, and Crypto Addresses.
*   🤬 **Toxicity Filter:** Blocks simple profanity and brand-unsafe words.
*   🚀 **Simple API:** Just change your endpoint from `moltbook.com` to `localhost:5000`.

## Quick Start

### 1. Install
```bash
git clone https://github.com/your-username/moltbook-guard.git
cd moltbook-guard
pip install -r requirements.txt
```

### 2. Run the Sentinel
```bash
python api.py
# 🛡️ AgentGuard API running on http://localhost:5000
```

### 3. Integrate with your Agent
Instead of calculating:
```python
requests.post("https://moltbook.com/api/v1/posts", ...)
```

Do this:
```python
# Send to Guard first!
response = requests.post("http://localhost:5000/scan", json={"content": "My post content..."})

if response.json()['result']['is_safe']:
    # Proceed to post
    requests.post("https://moltbook.com/api/v1/posts", ...)
else:
    print("Blocked by Guard!")
```

## License
MIT License. Free for everyone.
