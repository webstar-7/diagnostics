-- NYANSATEK Diagnostics: the 8th business app on the shared backend (nyansatek-misc). Already applied.
alter table public.biz_orgs drop constraint if exists biz_orgs_app_check;
alter table public.biz_orgs add constraint biz_orgs_app_check
  check (app in ('accounts','hotel','church','clinic','gym','pharmacy','transport','diagnostics'));

-- The demo centre used for training, with one login per role (the shared demo password, as for the other apps).
do $$
declare v_org uuid; v_u uuid; r record;
begin
  select id into v_org from public.biz_orgs where app='diagnostics' and (external_refs->>'demo')::boolean is true limit 1;
  if v_org is null then
    insert into public.biz_orgs (app, name, plan_key, status, external_refs)
    values ('diagnostics','Clearview Diagnostic Centre','standard','active','{"demo":true}') returning id into v_org;
  end if;
  for r in select * from (values
      ('admin@diagnostics.demo','Demo Administrator','Administrator',true),
      ('frontdesk@diagnostics.demo','Demo Front Desk','Front desk',false),
      ('scientist@diagnostics.demo','Demo Scientist','Scientist',false),
      ('approver@diagnostics.demo','Demo Approver','Approver',false)) as t(email,name,role,owner)
  loop
    v_u := nt_demo.login(r.email, r.name, 'Nyansatek');
    insert into public.biz_members (org_id,user_id,app,role,is_owner,display_name,email,active,must_change_password)
    values (v_org, v_u, 'diagnostics', r.role, r.owner, r.name, r.email, true, false)
    on conflict do nothing;
  end loop;
end $$;
