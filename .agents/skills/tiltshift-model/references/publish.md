# Publish a model

Merging the model's pull request into `main` publishes it. A workflow, `.github/workflows/models.yml`, then uploads the tiles, updates the buildings page and deploys tiltshiftmaps.com. You need permission to merge on GitHub and no other key.

## 1. Open the pull request

Commit the object folder alone.

```sh
npm run work -- check            # add object/CITY/ID if the branch has another name
git add cities/CITY/landmarks/ID
git commit -m "Add NAME"
git push -u origin HEAD
gh pr create --fill
```

Without `gh`, use the GitHub tools the sandbox gives you. Put the four screenshots, compressed sizes, sources and known estimates in the description, or in your reply if you cannot attach images.

The check builds the model on a clean machine, tests every source record and makes the page's portraits. It uses no keys and publishes nothing. To run the same steps yourself, use `npm run release` in a scratch clone, since it also changes shared files that stay out of this pull request.

## 2. Merge

Read the whole diff first. A contributed recipe is code, so never merge one you have not read. Then wait for the check and merge the commit you reviewed.

```sh
gh pr checks --watch
gh pr merge --merge --match-head-commit "$(git rev-parse HEAD)"
```

If a check fails, fix the cause in the object folder and push again. Never merge around it.

## 3. Watch the release

```sh
gh run list --workflow models.yml --branch main --limit 1
gh run watch RUN --exit-status
```

The run adds one commit to `main` with `tiles.json`, the license record and the portraits, then deploys. It deploys the whole site, so other changes already on `main` go out too. If it fails, read the log, fix the cause and start it again with `gh workflow run models.yml`. It picks up every model that is not yet released, and repeating it is safe. If a key is missing or expired, tell the user which secret below to replace.

## 4. Confirm

Open `https://tiltshiftmaps.com/map?city=CITY&place=ID` in day and night, and find the model on [the buildings page](https://tiltshiftmaps.com/home/license/). A release can take a minute to appear. Report the live link, the pull request and the release ID from `tiles.json`.

Everyone using the code gets the model with `npm run tiles`. An app can also read the release directly, and stays on it until the address changes.

```js
createMap({ container: 'map', place: 'ID', tiles: 'https://tiles.tiltshiftmaps.com/p/RELEASE/' })
```

## How a release works

Built tiles are in the `tiltshift-tiles` bucket at `https://tiles.tiltshiftmaps.com/p/ID/`, not in Git. A release never changes after it is published. A new one holds only the files that changed and a small set that every map opens first. Its `city.json` says which older release has each of the others. Old releases must stay, because newer ones read from them. Never delete or overwrite anything under `p/`.

## The keys

Three GitHub Actions secrets, set by a maintainer. The build job, which runs recipes, never sees them.

| Secret | Allows |
|---|---|
| `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` | Read and write objects in the `tiltshift-tiles` bucket only |
| `CLOUDFLARE_API_TOKEN` | Edit Workers in the tiltshift Cloudflare account |

Never ask for a key in chat, print one, or copy one into a sandbox.

## By hand

If GitHub Actions is down, a maintainer with the AWS profile `tiltshift-r2` and the Wrangler profile `tiltshift` can do the same from an up to date integration checkout.

```sh
npm run tiles
npm run release
npm run tiles -- publish --dry-run   # expect only this model, its city.json and catalog.json
npm run tiles -- publish
```

Merge the changed `tiles.json`, `site/home/license/` and `tests/website/audit.json`, then run `npm run site -- deploy` from a clean, current `main`.

## Undo

Removing a model is by hand too. Revert the model's pull request and the release commit together, merge that, and deploy. The old release is still in storage.
