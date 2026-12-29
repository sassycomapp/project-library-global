---
title: "shared-f-029-specification"
updated: "2026-12-28"
doc-id: "mb-079b4778"
type: feature
tags: ["media", "website pages"]
aliases: ["mb-079b4778"]
---
# shared-f-029 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The media library

1. Content & Website → Media shows every image as a thumbnail with its alternative text, size, upload date and where it is used, with search by name or alternative text, and the count against the plan's limit.
2. `upload_image(file, alt_text, decorative)` checks the role, the format (by the file's content, not its name), the size (20 MB) and the limit (rule 3), then reads the image's declared width and height before decoding and refuses anything over 50 megapixels with `image_too_large` (Pillow's decompression-bomb limit, `Image.MAX_IMAGE_PIXELS`, is set to 50,000,000 so a larger image is never decoded); it then decodes the image, resizes it to at most 2,000 pixels on the long side, writes it as WebP at quality 80 with no metadata, makes a 400-pixel thumbnail the same way, and stores one `files` row of `kind` `image`. A file that does not decode is refused as `invalid_image`.
3. The image limit is read from the plan (f-013 `plan_summary`: `enterprise`, else the product). At 80% the Owner receives one alert (f-005 `register_alert`); at the limit `upload_image` refuses with `image_limit`.
4. `set_alt_text`, `delete_image` (refused with `in_use` while any page, post, landing page or product holds the image) and `find_image_uses` complete the library. Uses are found from the registered places of 1.2 step 2.
5. Sample images (f-015 `is_sample`) do not count against the limit and are cleared with the sample data.
6. A restore from a bucket copy (f-008) leaves the `files` rows of `kind` `image` as they are, since the copies do not hold them.
7. After a Rebuild from the nightly copies (`spec-deployment` section 10), the `files` rows of `kind` `image` have no `file`. A placed image with no file shows a neutral placeholder with its alternative text on the public pages; the library lists the missing images with their uses under "Upload again", and `replace_image(image, file)` stores the new upload in the same row, so every place shows it at once.

### 1.2 Placing images

1. Edit mode (f-027 specification 1.3) opens the library for an image element: choose an image or upload one; the element stores the `files` id, its alternative text or `decorative`, and the crop shape of the place (for example 16:9 hero, 1:1 card).
2. Each feature that holds images registers the places with `register_image_place(feature, table, column)`, so `find_image_uses` covers pages, landing pages, blog posts, services and products.
3. Images are served from the instance with the `alt` attribute, width and height (no layout shift), and `loading="lazy"` below the first screen.

### 1.3 Video and audio

1. VideoDisplayComponent and AudioDisplayComponent take an address and work out the host from it when shown: `youtube`, `vimeo`, `dailymotion`, `spotify`, `apple_podcasts` or `direct` (an `https` address ending in `.mp4`, `.webm`, `.mp3`, `.m4a` or `.ogg`). An empty or unknown address hides the component.
2. A host's player loads only after cookie consent; before that the placeholder names the host with a Load button (f-026 specification 1.5). YouTube is embedded from `youtube-nocookie.com`.
3. A direct file plays in the browser's own player with controls and no autoplay.

### 1.4 Sections and motion

1. The `gallery` section of f-027 holds up to 24 images in a grid of thumbnails; selecting one opens it full size in a dialog with previous, next and close, all keyboard-reachable.
2. The carousel is `m3.Carousel`, advanced every 6 seconds by a Timer on the host form, with a pause and play button; it stops for good when the visitor moves it and does not start under reduced motion.
3. ParallaxComponent moves the hero background on scroll through CSS and minimal `anvil.js`; it is off under reduced motion; a token-based overlay keeps text over the image at AA contrast.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_images` | Team members | Search | Images with uses and the count | — |
| `upload_image` | Owner, Manager; team members from f-030 and product editors | File, alt text, decorative | Image | `invalid_image`, `too_large`, `image_too_large`, `image_limit`, `alt_required` |
| `set_alt_text` | Owner, Manager | Image, text | — | `alt_required` |
| `replace_image` | Owner, Manager | Image, file | Image | As `upload_image` |
| `delete_image` | Owner, Manager | Image | — | `in_use` |
| `find_image_uses` | Team members | Image | Places | — |

Server-only: `register_image_place` (features at start-up).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `files` rows of `kind` `image` | Library, every public page | `upload_image`, `set_alt_text`, `delete_image` |
| f-013 `plan_summary` | The limit | f-013 |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| YouTube, Vimeo, Dailymotion, Spotify, Apple Podcasts | Players by address, after consent | The placeholder stays with a link to the address |

## 5. Security

- The format is checked from the decoded content; SVG is refused, since it can carry script.
- Every embedded detail is removed on upload, so no location or device leaks from a photo.
- Only the listed hosts and `https` direct files are accepted as media addresses.

## 6. Text and languages

The library, placeholders and player labels exist in the five languages; alternative text is written in the business language.

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (components, motion and contrast); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the image limit alert); [[[default:anvil-docs/other-concepts/working-with-files/media/image-manipulation]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/image-manipulation.md) (resizing and thumbnails); [[[default:anvil-docs/other-concepts/working-with-files/media/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/quickstart.md) (uploaded files); [[[default:anvil-docs/client/customisation/javascript/accessing-javascript]]](C:/dev/project-library-global/anvil-docs/client/customisation/javascript/accessing-javascript.md) (parallax through anvil.js); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (missing images after a Rebuild); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md).
- **Built from:** [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-029/shared-f-029-schema]]](C:/dev/project-library-global/shared-features/shared-f-029/shared-f-029-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-029/tests]]](C:/dev/project-library-global/shared-features/shared-f-029/tests.md).
- **Topics:** media; website pages.
