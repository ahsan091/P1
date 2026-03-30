import bleach
from config import SECURITY_MODE

ALLOWED_TAGS = [
    'a', 'b', 'strong', 'i', 'em', 'p', 'br', 'ul', 'ol', 'li', 'h1', 'h2', 'h3', 'code', 'pre', 'blockquote'
]
ALLOWED_ATTRIBUTES = {
    'a': ['href', 'title', 'target'],
}

def sanitize_html(content):
    if SECURITY_MODE == 'secure':
        return bleach.clean(
            content,
            tags=ALLOWED_TAGS,
            attributes=ALLOWED_ATTRIBUTES,
            strip=True
        )
    # In vulnerable mode, return content as-is (simulating missing sanitization)
    return content

def is_secure_mode():
    return SECURITY_MODE == 'secure'
