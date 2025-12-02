
import sys
import os
from unittest.mock import MagicMock, patch

# Mock requests to avoid actual network calls if needed, but we want to test integration if possible.
# However, for this test, let's just import and check if the function exists and runs.
# We can mock the response from media_server.

import media_download
from media_download import api_get_video_list, VideoOption

def test_api_get_video_list():
    print("Testing api_get_video_list...")
    
    # Mock response from media_server
    mock_response = {
        "status": "success",
        "medias": [
            {
                "title": "Test Video",
                "thumbnail": "https://via.placeholder.com/150",
                "duration": 120,
                "url": "https://youtube.com/watch?v=test",
                "video_streams": [
                    {"quality": "720p", "size_text": "10MB", "url": "http://download.url"}
                ],
                "audio_streams": []
            }
        ]
    }
    
    with patch('requests.post') as mock_post:
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = mock_response
        
        # Also mock requests.get for thumbnail download
        with patch('requests.get') as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.content = b"fake_image_data"
            
            options = api_get_video_list(["https://youtube.com/watch?v=test"])
            
            assert len(options) == 1
            opt = options[0]
            assert opt.title == "Test Video"
            assert opt.quality == "720p"
            assert opt.thumbnail is not None
            print("api_get_video_list test passed!")

if __name__ == "__main__":
    try:
        test_api_get_video_list()
        print("All tests passed.")
    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()
