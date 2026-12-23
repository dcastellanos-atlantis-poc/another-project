# another-project

Second repository of the IDP-73 Atlantis PoC (iteration 6, several repos on one Atlantis).

`stacks/non-critical` has on purpose the same directory and the same Atlantis project
name (`lodgify-sandbox-non-critical`) as the `sandbox` repo. The server-side project
registry tells them apart by repository: environment, apply teams and Pulumi project
come from there, not from this repo. Its Pulumi project name is different
(`another-project-non-critical`), so the state does not collide with `sandbox`'s in the
shared non-critical backend. It reads `sandbox`'s base stack through a StackReference
(same environment, same backend).
