# Movies: ratings, plots & more

227 well-known films (Tamil, Telugu, Malayalam, Kannada, Hindi, English, Korean, Japanese...) with their real IMDb ratings, vote counts, runtimes and directors, and plot summaries from Wikipedia. Plus every film on IMDb with at least 1,000 votes (about 50,000) for wider searches.

## Source and licence

**Real.** Ratings, votes, runtimes, genres and directors: [IMDb Non-Commercial Datasets](https://developer.imdb.com/non-commercial-datasets/), for personal and non-commercial use only (fine for this event; do not ship it in a commercial product). Ratings are a snapshot from Dec 2026. Plots: English Wikipedia film articles, CC BY-SA 4.0 (the article is named in `wikipedia_title`; credit Wikipedia if you show plot text). The curated list (titles, original language) is ours (CC BY 4.0). There are no individual viewers or reviews in this dataset.

## Files

### `movies.csv` (227 rows, 920 KB)

Our 227 films.

| Column | Meaning | Values in this file | Missing |
|---|---|---|---|
| `movie_id` | Movie id | 227 distinct, e.g. M001 |  |
| `imdb_id` | IMDb title id (joins to the big file) | 227 distinct, e.g. tt0093603 |  |
| `title` | Title as commonly known | 227 distinct, e.g. Nayakan |  |
| `original_title` | Original title on IMDb | 227 distinct, e.g. Nayakan |  |
| `year` | Release year | 1972 to 2025 |  |
| `language` | Original language | English, Hindi, Japanese, Kannada, Korean, Malayalam, Tamil, Telugu |  |
| `runtime_min` | Runtime, minutes | 81 to 321 |  |
| `genres` | IMDb genres, separated by ; | 83 distinct, e.g. Crime; Drama |  |
| `directors` | Director(s) | 166 distinct, e.g. Mani Ratnam |  |
| `imdb_rating` | IMDb average rating, 1-10 | 6.1 to 9.3 |  |
| `imdb_votes` | Number of IMDb votes | 1417 to 3.27306e+06 |  |
| `wikipedia_title` | Wikipedia article the plot comes from | 227 distinct, e.g. Nayakan |  |
| `plot` | Plot summary from Wikipedia (blank if none found) | 227 distinct, e.g. In Thoothukudi, young Sakthivel "Velu" is arrested by the police, and an inspector tricks him into revealing the whereabouts of his anti-government union leader father. The police track his father and the inspector shoots him dead in front of Velu. After his father's funeral, an enraged Velu kills the inspector by stabbing him with a bayonet before fleeing to Bombay. All alone in Bombay, he is attacked by a group of boys, one of whom named Selva, recognising Velu as a fellow Tamilian, takes him to a house where he is adopted by Hussain, a benevolent smuggler residing in the Dharavi slum.
Years later, when Hussain falls ill, a young adult Velu manages a smuggling operation on his behalf. Velu's demand for a higher commission enrages Durai and his team of rival smugglers, who conspire with a corrupt police inspector, Kelkar, to arrest Hussain and murder him in custody under the guise of suicide. Velu enraged learning the truth, kills Kelkar with a hammer. Driven by guilt, he quietly supports Kelkar's widow and her mentally disabled son, Ajit; the widow, recognizing her husband’s corruption, accepts the aid.
Velu later rescues Neela, a young schoolgirl forced into prostitution, and marries her. They have two children, Surya and Charumathi. Velu’s influence grows exponentially as he protects the Dharavi residents, establishing himself as a parallel authority. When rival smugglers, the Reddy brothers, lose a high-stakes maritime smuggling bet to Velu, they launch a retaliatory assassination attempt through their men. Velu survives, but Neela is killed. After executing the first Reddy brother with a gun and having Selva and his men kill the remaining Reddy Brothers in revenge, Velu sends his children to Madras for their safety.
Decades later, Velu has transitioned into an unchallenged underworld don affectionately called "Velu Naicker." Surya and Charumathi return as adults. Surya gradually joins his father's syndicate despite Velu's warning. When Velu is unwell, Surya hires an assassin to kill a former henchman of Velu who had agreed to testify against him in court. But the police manage to track Surya and the assassin, and as they attempt to flee from the police, Surya accidentally hits a petrol station causing an explosion which kills him on the spot. Blaming her father's violent lifestyle for her brother's death, Charumathi severs all ties with Velu.
Years later, a relentless new Assistant commissioner of police (ACP), Patil, arrives with a directive to dismantle Bombay's criminal empires, prioritizing Velu. When Velu schedules a meeting with Patil, he discovers that the ACP is married to his estranged daughter Charumathi. As Patil launches a sweeping crackdown and arrests Velu's inner circle, Velu goes into hiding. Seeing many of his supporters in hospital, enduring immense pain because of the police beatings, a grief-stricken Velu coordinates a peaceful surrender through Charumathi.
Velu is arrested, but the prosecution's case collapses because the public, out of fierce loyalty to Velu, refuses to testify against him. Desperate, Patil locates Kelkar's widow and the adult Ajit, urging them to reveal the truth of the decades-old murder. The widow staunchly defends Velu's righteousness and refuses to cooperate, but a shocked Ajit learns for the first time that Velu had killed his father. Overcome with emotion, Velu briefly reconciles with Charumathi and meets his young grandson, Sakthivel before entering the court. However, due to lack of sufficient evidence, the court exonerates Velu. As a triumphant Velu steps out of the courthouse to greet a massive crowd of adoring supporters, Ajit emerges dressed in Kelkar's uniform and shoots Velu avenging his father's death. Velu dies surrounded by his mourning people as Ajit is apprehended. |  |

### `imdb_movies_1000_votes.csv` (49,723 rows, 5.1 MB)

Every feature film on IMDb with 1,000+ votes, most-voted first.

| Column | Meaning | Values in this file | Missing |
|---|---|---|---|
| `imdb_id` | IMDb title id | 49,723 distinct, e.g. tt0111161 |  |
| `title` | Title | 45,741 distinct, e.g. The Shawshank Redemption |  |
| `original_title` | Original title | 47,149 distinct, e.g. The Shawshank Redemption |  |
| `year` | Release year | 1906 to 2026 |  |
| `runtime_min` | Runtime, minutes | 43 to 776 | <1% |
| `genres` | Genres, separated by ; | 795 distinct, e.g. Drama | <1% |
| `directors` | Director(s) | 22,145 distinct, e.g. Frank Darabont | <1% |
| `imdb_rating` | IMDb average rating, 1-10 | 1 to 10 |  |
| `imdb_votes` | IMDb votes | 1000 to 3.27306e+06 |  |
| `in_curated_list` | True if it is also in movies.csv | True / False |  |

## Notes

- Like real data, it may have gaps, duplicate rows and outliers. Check before you trust a number.
- `language` is the film's original language, curated by hand; IMDb's files do not include it, so `imdb_movies_1000_votes.csv` has no language column (`original_title` often hints at it).
- Files are UTF-8 CSV with a header row. Open them in Python/pandas, R, Excel or Google Sheets (large files may be too big for Sheets).
