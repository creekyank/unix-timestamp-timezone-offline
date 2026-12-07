from pathlib import Path

def test_tool_html():
    html = (Path(__file__).parent / 'index.html').read_text(encoding='utf-8')
    assert '<html' in html and '</html>' in html
    assert '<script>' in html and len(html) > 2500
    print('TEST_OK')

if __name__ == '__main__':
    test_tool_html()
