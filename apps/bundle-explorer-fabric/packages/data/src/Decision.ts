// Declare decision rows and access policies. Build from the app root with npm run build.
import { date, entity, role, text, uuid } from '@microsoft/rayfin-core';

// Append-only: no update or delete role. History cannot be edited, even by its owner.
@entity()
@role('authenticated', 'read')
@role('authenticated', 'create', {
  policy: (claims, item) => claims.sub.eq(item.owner_id).and(
    item.kind.eq('pin').and(item.role.eq('Category Manager'))
      .or(item.kind.eq('approve').or(item.kind.eq('reject')).and(item.role.eq('Sales Lead')))
      .or(item.kind.eq('comment').and(item.role.eq('Category Manager').or(item.role.eq('Sales Lead')).or(item.role.eq('Analyst'))))
  ),
})
export class Decision {
  @uuid() id!: string;
  @text({ max: 64 }) proposal_id!: string;
  @text({ max: 16 }) kind!: string;
  @text({ max: 4000 }) payload!: string;
  @text({ max: 64 }) country!: string;
  @text({ max: 255 }) by!: string;
  @text({ max: 32 }) role!: string;
  @date() at!: Date;
  @text({ max: 200 }) owner_id!: string;
}
