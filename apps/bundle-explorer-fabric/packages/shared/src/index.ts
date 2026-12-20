// Share browser safe data contracts. Run npm run typecheck from the app root.
export interface DecisionRecord {
  id: string;
  proposal_id: string;
  kind: string;
  payload: string;
  country: string;
  by: string;
  role: string;
  at: Date;
  owner_id: string;
}
export type UniversalAppSchema = { Decision: DecisionRecord };
