# Project 3: AI Recommendation Logic — Tech Stack Recommender

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("=" * 60)
print("   DecodeLabs — Tech Stack Recommender")
print("   Powered by TF-IDF + Cosine Similarity")
print("=" * 60)

df = pd.read_csv('raw_skills.csv')
print(f"\n✅ Knowledge base loaded: {len(df)} job roles available")
print(f"📋 Available roles: {list(df['job_role'].values)}\n")

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(df['skills'])

print(f"🧮 Vocabulary size: {len(vectorizer.vocabulary_)} unique skills")
print(f"📐 Vector space shape: {tfidf_matrix.shape}")
print("   (rows=job roles, columns=unique skills)\n")

print("-" * 60)
print("🎯 SKILL INGESTION — Enter your skills one by one")
print("   (Minimum 3 skills required for accurate matching)")
print("-" * 60)

user_skills = []
skill_count = 1

while True:
    skill = input(f"   Enter skill {skill_count} (or 'done' to finish): ").strip()
    if skill.lower() == 'done':
        if len(user_skills) < 3:
            print(f"   ⚠️  You need at least 3 skills. You have {len(user_skills)}. Keep going!")
            continue
        break
    elif skill == "":
        print("   ⚠️  Please enter a valid skill.")
        continue
    else:
        user_skills.append(skill)
        print(f"   ✅ '{skill}' added to your profile")
        skill_count += 1

user_profile_text = " ".join(user_skills)
user_vector = vectorizer.transform([user_profile_text])

print(f"\n👤 Your skill profile: {user_skills}")
print(f"📊 Profile vector density: {user_vector.nnz} active dimensions")

similarity_scores = cosine_similarity(user_vector, tfidf_matrix).flatten()

df['match_score'] = similarity_scores
df_sorted = df.sort_values('match_score', ascending=False)

top_n = 3
top_recommendations = df_sorted.head(top_n)

print("\n" + "=" * 60)
print(f"   🏆 TOP {top_n} CAREER PATH RECOMMENDATIONS")
print("=" * 60)

for rank, (_, row) in enumerate(top_recommendations.iterrows(), 1):
    score_percent = round(row['match_score'] * 100, 1)
    medal = ["🥇", "🥈", "🥉"][rank - 1]

    print(f"\n{medal} Rank {rank}: {row['job_role']}")
    print(f"   Match Score  : {score_percent}%")
    print(f"   Required Skills: {row['skills']}")

    role_skills = set(row['skills'].lower().split())
    user_skills_lower = set(s.lower() for s in user_skills)
    matched = user_skills_lower.intersection(role_skills)
    missing = user_skills_lower - role_skills

    if matched:
        print(f"   ✅ Your matching skills : {matched}")
    if missing:
        print(f"   📚 Skills to learn next : {missing}")

print("\n" + "=" * 60)
print("💡 TIP: The higher the match score, the more aligned")
print("   your current skills are with that career path.")
print("=" * 60)