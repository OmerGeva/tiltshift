# Publish a model

A model is live for everyone when three things agree: its folder is on `main`, its tiles are in public storage, and `tiles.json` on `main` names that release. The site then needs one deploy.

## How a release works

Built tiles are in the `tiltshift-tiles` bucket at `https://tiles.tiltshiftmaps.com/p/ID/`, not in Git. A release never changes after it is published. A new one holds only the files that changed and a small set that every map opens first. Its `city.json` says which older release has each of the others. Old releases must stay, because newer ones read from them. Never delete or overwrite anything under `p/`.

## 1. Merge the model

Open a pull request with the object folder alone and get it merged. Read a contributed recipe before running it.

## 2. Upload

You need the AWS CLI and a key for the bucket in the AWS profile `tiltshift-r2`. If it is missing, ask the user to add it themselves. Never ask for a key in chat or print one.

```sh
npm run work -- start integration publish-ID --install   # from the base checkout, on current main
npm run tiles                                            # start from the pinned release
npm run model -- add CITY ID                             # once for each model
npm run tiles -- publish --dry-run
```

`add` compiles the model into the local tiles and updates that city's manifest, the catalog and the receipt. The dry run checks every source record, then lists what changed. For one model expect `catalog.json`, `CITY/city.json`, one or two `.bkm` files and a `source.json`. If ordinary tiles or other models are listed, stop and find out why.

After the user agrees, publish.

```sh
npm run tiles -- publish
```

This uploads the files, reads them back from the public address, and updates `tiles.json` last. After an error, run it again. Uploading alone changes nothing for visitors.

If someone else published in the meantime, update your branch to `main` and take its `tiles.json`. Then repeat from `npm run tiles`.

## 3. Put it in the code

Commit `tiles.json` alone and open a second pull request. After it merges, everyone gets the model with `npm run tiles`. An app can also read the release directly.

```js
createMap({ container: 'map', place: 'ID', tiles: 'https://tiles.tiltshiftmaps.com/p/RELEASE/' })
```

An app stays on the release it names until that address changes.

## 4. Put it on the site

Work from a clean checkout of current `main` with its tiles downloaded.

```sh
npm run tiles
npm run site -- serve
```

Open the printed address at `/map?city=CITY&place=ID`. Check day and night, then a neighboring place and another city. After the user agrees, deploy.

```sh
npm run site -- deploy
```

The deploy needs a Wrangler login in the profile `tiltshift`, and refuses to run unless the checkout matches `main` on GitHub. It replaces the whole site, so mention any other changes on `main` that go out with it. Then open the same link on tiltshiftmaps.com. A new release can take a minute to appear.

The [buildings page](https://tiltshiftmaps.com/home/license/) has a portrait and license record for each model. Those files belong to the `website` area. Update them in their own change with `tests/website/audit.py --live`, `tests/website/portraits.mjs ID` and `tests/website/license.mjs`, in that order.

## Undo

Restore the earlier `tiles.json` through a pull request and deploy again. The old release is still there.
