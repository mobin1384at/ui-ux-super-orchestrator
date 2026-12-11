# Prepare a release

The source tree can be published as a GitHub repository after maintainer review. It contains no checked-in credentials, private application, external configuration, production screenshot or live data. The workflow has read-only token permissions and does not publish.

1. Review licensing and provenance, including [NOTICE](../NOTICE.md). Set the repository description and verify the account and intended visibility. Use a new repository or a reviewed change to an existing one. Enable private vulnerability reporting if available.
2. Run the commands in the [README](../README.md) on the tree to publish. Update `CHANGELOG.md`, evidence, version constants and the skill manifest together. Confirm the version in the skill header, installer manifest and tests. Recheck redactions, task links and current host documentation.
3. Generate the source archive twice using `python3 tools/package.py --output dist`. Compare checksums from the same environment. Extract a clean copy and verify the manifest, smoke install and tests. The source archive includes the GitHub Actions workflow, generated web adapter and offline examples.
4. Commit the reviewed tree. Tag the matching commit `v2.2.0`. Attach the source archive and its recorded SHA-256 to the matching release when authorized. Treat checksums as integrity data and use your provenance verification process. Issue a new patch tag for any replacement contents.

Restore a previous installed version with [the rollback procedure](migration.md).

## Hosted skill uploads

Use the contents of `skills/ui-ux-super-orchestrator/` for a skill folder upload. For a ZIP uploader, put `SKILL.md` at the ZIP root and preserve `references/`, `assets/` and `scripts/`. Upload rules for the enclosing repository and a skill folder differ. The outer archive includes examples, images, tests and CI.

Gemini's skill-upload guidance lists JavaScript among offline script formats and rejects some other file types. Some host versions or configurations use narrower allowlists. The skill includes `LICENSE.txt` and stores the browser probe in `scripts/browser_probe.js.txt` as a plain-text resource. The local Python runner reads those exact bytes when Playwright is available. Browser execution depends on the host and environment. Hosted systems that only provide instructions can use the review workflow and record missing runtime proof. Keep the full local copy for reproducible tests. [Gemini Skills upload guidance](https://support.google.com/gemini/answer/18977944?hl=en)

If a host rejects optional host metadata, omit `agents/openai.yaml` only from the uploaded copy. Keep the manifest-verified release intact for local installation.

## ChatGPT Web adapter

Use `GPT_CUSTOM_INSTRUCTIONS.md` at the root of the release archive. `python3 tools/package.py --output dist` writes the same adapter separately and prints SHA-256 for both files. The adapter is regenerated from `SKILL.md` and the canonical intake and brief in `references/styles.md`.

Paste the generated text into Instructions in the GPT editor. To provide deeper reference material, add `styles.md`, `direction.md`, `review.md` and any applicable reference files to Knowledge. In a chat with an HTML or screenshot sample, ask for review evidence that the available capabilities can actually obtain. [Create or edit a GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt)
