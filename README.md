# E. Santos Electric Services

A static website for E. Santos Electric Services in Manchester, New Hampshire. Open `index.html` in a browser to preview it. The site uses HTML, CSS, and local image files and requires no build step.

## Add your project photos

Two labeled inserts are ready in `index.html`. Put your photos in `assets/` and add each image tag on the line after its named insertion comment. The placeholder disappears as soon as an image tag is present.

**Hero photo insertion** works best with a wide shot of a finished installation. Start with a 1600 × 1200 image and keep the subject near the center for the wider crop on phones.

```html
<img src="./assets/featured-installation.jpg" alt="Describe the visible work" width="1600" height="1200" fetchpriority="high">
```

**Detail photo insertion** works best with a close-up that shows the fit and finish of the work. Start with a 1250 × 1000 image.

```html
<img src="./assets/workmanship-detail.jpg" alt="Describe the visible detail" width="1250" height="1000" loading="lazy">
```

Set `width` and `height` to your file’s actual dimensions, use its actual filename and extension, and describe what the photo shows in `alt`. JPEG and WebP both work. Preview on desktop and mobile before committing the photos and the updated `index.html` to `main`.

## Publish on GitHub Pages

1. Put the contents of this folder at the root of your new GitHub repository. Keep `assets/` and `.nojekyll` alongside `index.html`.
2. Push the files to `main`. In the repository's **Settings → Pages**, choose **Deploy from a branch**, select **main** and **/(root)**, and save. [GitHub Pages publishing setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
3. Verify your domain in GitHub and save `esantoselectric.net` under **Settings → Pages → Custom domain**. Set the apex DNS records at your domain provider using GitHub’s current values. [GitHub custom-domain setup](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
4. Select **Enforce HTTPS** when GitHub makes it available. Open `https://esantoselectric.net/` and check the homepage.

## Site assets

- `assets/es-santos-logo.webp` and `assets/es-santos-icon.png` come from the supplied transparent company logo.
- Barlow Condensed and Manrope are served from `assets/fonts/` with their SIL Open Font Licenses.
- The service list, credentials, and contact details come from the supplied cards and brief. The phone and email links open the visitor’s calling or mail app.
