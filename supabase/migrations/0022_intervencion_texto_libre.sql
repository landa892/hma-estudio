-- Permite describir la intervencion con palabras propias y guardar su version
-- en ingles para las fichas del sitio bilingue. Los valores anteriores quedan
-- intactos en la columna existente.

do $guarda$
begin
  if to_regclass('public.obras') is null then
    raise exception 'Falta la tabla obras: aplica primero las migraciones iniciales.';
  end if;
  if not exists (
    select 1 from information_schema.columns
    where table_schema = 'public'
      and table_name = 'obras'
      and column_name = 'intervencion'
  ) then
    raise exception 'Falta la columna intervencion: aplica antes 0016_intervencion.sql.';
  end if;
end
$guarda$;

alter table public.obras
  add column if not exists intervencion_en text;

alter table public.obras
  drop constraint if exists obras_intervencion_check;

comment on column public.obras.intervencion is
  'Descripcion libre de la intervencion; conserva los valores historicos de disciplina.';
comment on column public.obras.intervencion_en is
  'Traduccion inglesa de una intervencion personalizada.';
