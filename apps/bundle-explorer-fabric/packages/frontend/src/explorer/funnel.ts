// Prepare funnel counts and labels from a summarized cohort. Run npm test after npm install.
import type { Cohort, summarize } from './data'

export type WindowDays = NonNullable<Parameters<typeof summarize>[2]>

export function funnel(group: Pick<Cohort, 'buyers' | 'eligible' | 'back'>, windowDays: WindowDays, buyerLabel = 'First-time buyers') {
  const buyers = group.buyers
  const eligible = Math.min(buyers, group.eligible)
  return {
    buyers, eligible, tooRecent: buyers - eligible, back: Math.min(eligible, group.back),
    labels: {
      buyers: buyerLabel,
      eligible: `Had a full ${windowDays} days of follow-up`,
      tooRecent: `${buyers-eligible===1 ? 'buyer had' : 'buyers had'} less than ${windowDays} days of follow-up and ${buyers-eligible===1 ? 'is' : 'are'} excluded from this rate.`,
      back: `Came back within ${windowDays} days`
    }
  }
}

