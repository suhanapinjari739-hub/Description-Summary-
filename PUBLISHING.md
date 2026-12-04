# Publish the project on GitHub Pages

1. Sign in to GitHub.
2. Create a **new public repository** for this project.
3. Upload these five files directly into the top level of the repository:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`
4. Make sure the files are not inside another folder in the repository.
5. Open the repository's **Settings**.
6. Select **Pages** in the left-side menu.
7. Under **Build and deployment**, choose **Deploy from a branch**.
8. Select branch **main**.
9. Select folder **/ (root)**.
10. Select **Save**.
11. Wait for GitHub Pages to publish the site.
12. Open the website link shown on the Pages settings screen. It normally has this form:
    `https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/`

## Troubleshooting

### A file is missing

- Check that all five files are uploaded to the top level of the repository.
- Check spelling and capitalization. The names must be `shipment_summary.py` and `orders.csv`.
- Make sure the files are not inside a subfolder.
- Refresh the published page after checking the files.

### My changes do not appear yet

- Save and commit the changed file to the `main` branch.
- Wait a few minutes for GitHub Pages to publish the update.
- Refresh the page. If the old version still appears, try a hard refresh or open the page in a private/incognito window.
