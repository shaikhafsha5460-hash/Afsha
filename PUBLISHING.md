# Publish the project on GitHub Pages

1. Sign in to GitHub and create a **new public repository**.
2. Open the new repository.
3. Upload these five files directly into the repository's top level (the main folder):
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`
4. Check that the files are not inside another folder.
5. Open the repository's **Settings**.
6. Select **Pages** from the sidebar.
7. Under **Build and deployment**, choose **Deploy from a branch**.
8. Select branch **main** and folder **/ (root)**.
9. Click **Save**.
10. Wait for GitHub Pages to publish the site. Return to the Pages screen and open the website link shown there.

## Troubleshooting

### A project file is missing

Make sure `index.html`, `shipment_summary.py`, and `orders.csv` are all in the repository's top level, with exactly those filenames. File names are case-sensitive on GitHub Pages. If you changed a filename or moved a file into a folder, update it so the three files are together again.

### My changes do not appear yet

After uploading edits, wait a few minutes for GitHub Pages to publish them. Then refresh the page. If the old version still appears, do a hard refresh (Ctrl+F5) or open the link in a private/incognito window. Also check the Pages screen in repository Settings for the latest deployment status.
