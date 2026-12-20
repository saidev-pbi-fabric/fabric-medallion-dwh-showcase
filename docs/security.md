# Security and access

## Report readers

The semantic model has no row-level security.
Anyone granted access to the model is not restricted by a model country role.
The project uses public sample data and a single user for this learning scenario.
Add and test appropriate access rules before using sensitive data.

## App users

The Fabric app requires sign-in to reach protected content.
Signed-in users can save decision rows; the recorded tests show entries persist in the SQL database.
The app provides Category Manager, Sales Lead and Analyst roles for different actions.
Users choose these roles on screen, so sign-in does not establish their role.

The database rejects a forged owner and role-action combinations that the demo rules disallow.
It checks the selected role against the action, not against the user's identity.
Decision history is append-only: update and delete operations are unavailable.
Correct a saved decision by adding a comment.

The negative tests used one signed-in identity, not a second real user.
Map identities to trusted roles and test access with multiple users before real use.
See the [app README](../apps/bundle-explorer-fabric/README.md), [decision evidence](proofs/fabric-decisions/README.md) and [negative tests](proofs/fabric-decisions/negative-tests-final.txt).
