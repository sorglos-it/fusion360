# Troubleshooting

| Message or symptom | Cause | What to do |
| --- | --- | --- |
| OK stays grey | no point, or an impossible hole | check the selection and the custom values |
| Enter a name for the template | *Save as template* with an empty name | type a name first |
| Holes point out of the part | the sketch normal points the other way | tick **Flip direction** |
| No hole in a body of another component | holes go into the active component | activate that component first |
| No matching toolbar panel found | the SOLID panels moved in this Fusion version | report it with the Fusion version |

## Known limits

- Not yet tested in Fusion itself: hole creation, counterbore, flipping and the proxy case (bodies in occurrences).
- The hole bottom is flat (tip angle 180°).
