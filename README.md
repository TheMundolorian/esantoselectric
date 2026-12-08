# E. Santos Electric Services

A static website for a Manchester, New Hampshire electrician serving New Hampshire and Massachusetts. GitHub Pages publishes the HTML and assets from the root of `main`.

## Preview and update

Run `python -m http.server 8000` from the repository root, then open [the local preview](http://localhost:8000/). The service and area links use directory URLs, which the server opens as HTML pages.

Edit services, areas, and common questions in `site_source/content.py`. The shared layout and page templates are in `site_source/build.py`. Styles are in `styles.css`. After changing the page templates or content, regenerate the HTML, sitemap, and robots file with Python 3.10 or later by running `python -B site_source/build.py`.

Commit the source and the regenerated pages together. GitHub Pages serves those files directly. The company logo and licensed font files live in `assets/`.

## Contact links

“Request a quote” opens the contact page. The page lets visitors call Edgar Santos or open their email app with a quote-request subject.
