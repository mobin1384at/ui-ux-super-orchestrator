# Responsible reporting

For a security issue, use private vulnerability reporting on the hosting platform if enabled, or contact the maintainer privately through their verified profile. Avoid public proof containing credentials, personal information, private screens or a working exploit. Provide the release version, affected component and a minimal synthetic reproduction.

## Trust boundaries

Review external files before execution. The static scanner treats target code as text. Browser mode executes local HTML and embedded JavaScript, including both sides of a browser comparison. Use a disposable, restricted environment for untrusted material. Network interception and offline browser settings do not sandbox hostile code. Never point the probe at private sessions or production actions. Run project-specific tools only after checking scripts and hooks.

The installer works on a chosen local project. Protect the local copy and backup, inspect version differences and never commit sensitive backups. A bundled hash can detect changes relative to the supplied inventory. It cannot authenticate a modified download. Verify release provenance separately.
