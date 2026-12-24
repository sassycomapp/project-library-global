# Removal request R4, approved by David 2026-12-24: f-029-AT-20 had a Staff member writing blog posts
from ed import *
p=SF+'f-029/tests.md'
apply([(p,'| f-029-AT-20 | A Staff member who writes blog posts | Upload an image from the blog editor; call `delete_image` | Upload works; delete is refused | 9 | SC |','| f-029-AT-20 | A Staff member | Call `upload_image`; call `delete_image` | Both are refused | 9 | SC |')])
