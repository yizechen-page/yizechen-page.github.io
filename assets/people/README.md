## Member photos

In GitHub, open assets/people, choose Add file → Upload files, then upload photos named as shown below. Commit the upload; the next build discovers them automatically. Use lowercase extensions .jpg, .jpeg, .png, or .webp. Use only one format per member (if several exist, JPG takes priority). Square images of at least 500×500 pixels work best. Portraits are displayed in square crops. Missing or broken photos display default.png, the supplied crest.

| Member | Example filename |
| --- | --- |
| Nardos Abera | nardos-abera.jpg |
| Mariam Mughees | mariam-mughees.jpg |
| Xuan He | xuan-he.jpg |
| Chengyang Gu | chengyang-gu.jpg |
| Siyang Li | siyang-li.jpg |
| Chen Yang | chen-yang.jpg |
| Peixian Huang | peixian-huang.jpg |
| Omar Tounsi | omar-tounsi.jpg |
| Jaskeerat Singh | jaskeerat-singh.jpg |
| Xiaogui Zheng | xiaogui-zheng.jpg |

## Edit names, roles, links, or descriptions

Edit content/members.json. Each member has name, photo (filename stem without extension), role, email, url (optional profile link), and description (optional short bio/advising note). Keep JSON commas and quotation marks valid. To add a member, copy an existing object into the desired group's members array, change the fields, and upload their photo using the matching stem. Do not edit the generated dist/people.html.

