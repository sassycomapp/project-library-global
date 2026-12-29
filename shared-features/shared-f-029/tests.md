---
title: "shared-f-029-tests"
updated: "2026-12-28"
doc-id: "mb-5767446d"
type: test
tags: ["media", "testing"]
aliases: ["mb-5767446d"]
---
# shared-f-029 — Acceptance tests

Shared by every product that uses f-029. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-029-AT-01 | — | Upload a 12 MB JPEG of 6,000 pixels with alternative text | One image is stored, 2,000 pixels on the long side, WebP, with a thumbnail; the original is not kept | 1, 2 | LG |
| f-029-AT-02 | A photo carrying GPS location | Upload it; read the stored copy's metadata | No location, date or camera detail remains | 2 | SC |
| f-029-AT-03 | — | Upload an SVG, a 25 MB JPEG, and a text file renamed `.jpg` | Each is refused (`invalid_image`, `too_large`, `invalid_image`) | 2 | SC |
| f-029-AT-04 | — | Upload a 1 MB PNG declaring 20,000 × 20,000 pixels | Refused as `image_too_large`; the image is never decoded and the server's memory does not rise | 2 | SC |
| f-029-AT-05 | Mybizz-CS with 399 images | Upload one | Stored; the Owner receives the 80% alert once | 3 | BR |
| f-029-AT-06 | Mybizz-CS with 500 images | Upload one | Refused as `image_limit` with the message to delete unused images or take Enterprise; no image is removed | 3 | BR |
| f-029-AT-07 | Mybizz-Ecom with 999 images; then Enterprise with 2,999 | Upload one in each | Both stored; the next upload in each is refused | 3 | BR |
| f-029-AT-08 | 20 sample images present | Read the count | Sample images do not count | 3 | BR |
| f-029-AT-09 | Images in the library | Run the nightly copy and the exit export | No media library image is in the bucket; order brief and delivery files are | 4 | DM |
| f-029-AT-10 | Images placed on Home and About; a Rebuild from the nightly copy | Open Home; open the library; upload the original again with Upload again | Home shows a placeholder with the alternative text; the library lists the image with its two uses; after the upload both pages show it | 4 | DM |
| f-029-AT-11 | — | Place an image with no alternative text and not decorative | Refused as `alt_required` | 5 | SC |
| f-029-AT-12 | A decorative image placed | Fetch the page | The image has `alt=""` | 5 | LG |
| f-029-AT-13 | — | Set a video address on YouTube, Vimeo and Dailymotion, an audio address on Spotify and Apple Podcasts, and a direct `.mp4` | Each shows the right player; the direct file has controls and no autoplay | 6 | LG |
| f-029-AT-14 | A first visit | Open a page with a YouTube video | The placeholder names YouTube; after Load, the player comes from `youtube-nocookie.com` | 6 | SC |
| f-029-AT-15 | — | Set a video address `http://` or on another host | Refused; the component stays hidden | 6 | SC |
| f-029-AT-16 | An image used on the About page | Delete it | Refused as `in_use`; the library names the About page | 7 | BR |
| f-029-AT-17 | A carousel on Home | Wait 6 seconds; press pause; move it by hand | It advances, pauses, and does not restart | 8 | LG |
| f-029-AT-18 | The device asks for reduced motion | Open Home | No parallax, no carousel rotation | 8 | LG |
| f-029-AT-19 | Text over a hero image | Run the contrast check | AA passes | 8 | LG |
| f-029-AT-20 | A Staff member | Call `upload_image`; call `delete_image` | Both are refused | 9 | SC |
| f-029-AT-21 | A gallery of 10 images | Open one and move with the keyboard | The dialog opens; previous, next and close work by keyboard | 8 | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-029/specification]]](C:/dev/project-library-global/shared-features/shared-f-029/specification.md).
- **Topics:** media; testing.
