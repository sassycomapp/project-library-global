---
title: "anvil.image"
doc-id: "mb-0cfcecb1"
updated: "2026-12-28"
type: manual-page
tags: ["media"]
aliases: ["mb-0cfcecb1"]
---
## `anvil.image` Module

#### Classes

[`ImageException`](#ImageException)

#### Functions

[`generate_thumbnail`](#generate_thumbnail) [`get_dimensions`](#get_dimensions) [`rotate`](#rotate)

## Classes

### `ImageException`

---

Create a new 'ImageException' object

#### Constructor

`ImageException()`

---

## Functions

#### `generate_thumbnail(image_media, max_size) → anvil.Media instance`

Resize the supplied image so that neither width nor height exceeds max_size (in pixels).

Pass in an anvil.Media object representing the image.

---

#### `get_dimensions(image_media)`

Get the dimensions of an image (width, height).

Pass in an anvil.Media object representing the image.

---

#### `rotate(image_media, angle) → anvil.Media instance`

Rotate the supplied image clockwise by the given number of degrees.

Pass in an anvil.Media object representing the image.

## Links

- **Uses:** [[[default:anvil-docs/api/_index]]](C:/dev/project-library-global/anvil-docs/api/_index.md) (all modules); [[[default:anvil-docs/other-concepts/working-with-files/media/image-manipulation]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/image-manipulation.md) (working with images).
- **Topics:** media.
