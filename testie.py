from yt_dlp.extractor.common import InfoExtractor

class TestIE(InfoExtractor):
    _VALID_URL = 'h:h'

    def _real_extract(self, url):
        return {"id": "1", "url": "https://example.com", "description": "https://www.youtube.com/watch?v=qwertyuiopa\nhttps://www.youtube.com/watch?v=qwertyuiopb"}
