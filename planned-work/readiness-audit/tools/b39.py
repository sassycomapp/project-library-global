from ed import *
L=PL('mb-3-cs'); S=L+'docs-standard-local/'
apply([
(S+'scaffold-spec.md',"""│   ├── HomePage/
│   │   ├── HomePageClassicTemplate/     (local)
│   │   ├── HomePageServicesTemplate/    (local)
│   │   ├── HomePageBookingTemplate/     (local)
│   │   └── HomePageMinimalistTemplate/  (local)
""","""│   ├── HomePage/                  one form; classic, services, booking and minimalist are section orders (f-058)
"""),
(S+'scaffold-spec.md',"The four homepage templates, two blog list templates, three blog post templates and three landing page templates are the 12 page templates of `DESIGN.md` (Template and Layout Architecture). Each is a form in its parent's folder, loaded into the parent's content panel by the parent's template field (`business_profile.homepage_template`, `business_profile.blog_list_view`, `blog_posts.template`, `landing_pages.template_type`).",
 "The two blog list templates, three blog post templates and three landing page templates of `DESIGN.md` (Template and Layout Architecture) are each a form in its parent's folder, loaded into the parent's content panel by the parent's template field (`business_profile.blog_list_view`, `blog_posts.template`, `landing_pages.template_type`). The four homepage layouts are not forms: `HomePage` orders and shows its sections by `business_profile.homepage_template` (f-058)."),
(S+'custom-component-requirements-matrix.md',"Page layouts (homepage, blog and landing page templates) are forms, not custom components;",
 "Page layouts (the blog and landing page templates, which are forms, and the homepage layouts, which are section orders of one HomePage form) are not custom components;"),
(L+'docs-local/DESIGN.md',"Page layouts are forms built from shared sections and components; they are not custom components.",
 "Page layouts are built from shared sections and components; they are not custom components. The blog and landing page templates are forms. The four homepage templates are section orders of the one HomePage form (f-058)."),
])
