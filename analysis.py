import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
import re
warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*80)
print("COMPREHENSIVE ONLINE LEARNING PLATFORM ANALYSIS")
print("="*80)
print("\nLoading datasets from 4 major platforms...")

try:
    skillshare_df = pd.read_csv('attached_assets/skillshare_1762487837005.csv')
    edx_df = pd.read_csv('attached_assets/edx_1762487837006.csv')
    udemy_df = pd.read_csv('attached_assets/Udemy_1762487837006.csv')
    coursera_df = pd.read_csv('attached_assets/Coursera_1762487837007.csv')
    print(f"✓ Skillshare: {len(skillshare_df):,} courses")
    print(f"✓ edX: {len(edx_df):,} courses")
    print(f"✓ Udemy: {len(udemy_df):,} courses")
    print(f"✓ Coursera: {len(coursera_df):,} courses")
    print(f"\nTOTAL COURSES ANALYZED: {len(skillshare_df) + len(edx_df) + len(udemy_df) + len(coursera_df):,}")
except Exception as e:
    print(f"Error loading data: {e}")
    exit(1)

print("\n" + "="*80)
print("DATA PREPROCESSING & CLEANING")
print("="*80)

def clean_duration(duration_str):
    if pd.isna(duration_str):
        return np.nan
    try:
        hours = 0
        minutes = 0
        duration_str = str(duration_str).lower()
        
        hour_match = re.search(r'(\d+\.?\d*)\s*(?:total\s+)?h', duration_str)
        if hour_match:
            hours = float(hour_match.group(1))
        
        min_match = re.search(r'(\d+)\s*m', duration_str)
        if min_match:
            minutes = float(min_match.group(1))
        
        total_hours = hours + (minutes / 60)
        return total_hours if total_hours > 0 else np.nan
    except:
        return np.nan

def clean_student_count(student_str):
    if pd.isna(student_str):
        return np.nan
    try:
        student_str = str(student_str).replace(',', '').replace('students', '').replace('k', '000').strip()
        return float(student_str)
    except:
        return np.nan

def clean_review_count(review_str):
    if pd.isna(review_str):
        return np.nan
    try:
        review_str = str(review_str).replace(',', '').replace('k', '000').strip()
        return float(review_str)
    except:
        return np.nan

def clean_lectures(lecture_str):
    if pd.isna(lecture_str):
        return np.nan
    try:
        lecture_str = str(lecture_str).replace('lectures', '').replace(',', '').strip()
        return float(lecture_str)
    except:
        return np.nan

skillshare_df['duration_hours'] = skillshare_df['duration'].apply(clean_duration)
skillshare_df['student_count'] = skillshare_df['students'].apply(clean_student_count)
skillshare_df['platform'] = 'Skillshare'

edx_df['platform'] = 'edX'

udemy_df['duration_hours'] = udemy_df['duration'].apply(clean_duration)
udemy_df['review_count'] = udemy_df['reviewcount'].apply(clean_review_count)
udemy_df['lecture_count'] = udemy_df['lectures'].apply(clean_lectures)
udemy_df['platform'] = 'Udemy'

coursera_df['review_count'] = coursera_df['reviewcount'].apply(clean_review_count)
coursera_df['platform'] = 'Coursera'

print("✓ Duration parsing completed")
print("✓ Student/review counts normalized")
print("✓ Platform tags added")

print("\n" + "="*80)
print("PLATFORM OVERVIEW & STATISTICS")
print("="*80)

print("\n--- SKILLSHARE ---")
print(f"Total Courses: {len(skillshare_df):,}")
print(f"Average Duration: {skillshare_df['duration_hours'].mean():.2f} hours")
print(f"Median Duration: {skillshare_df['duration_hours'].median():.2f} hours")
print(f"Average Students per Course: {skillshare_df['student_count'].mean():,.0f}")
print(f"Median Students per Course: {skillshare_df['student_count'].median():,.0f}")
print(f"Total Students Across All Courses: {skillshare_df['student_count'].sum():,.0f}")
print(f"Unique Instructors: {skillshare_df['instructor'].nunique():,}")

print("\n--- EDX ---")
print(f"Total Courses: {len(edx_df):,}")
print(f"Unique Institutions: {edx_df['institution'].nunique():,}")
print(f"Unique Subjects: {edx_df['subject'].nunique():,}")
print(f"Unique Levels: {edx_df['level'].nunique():,}")

print("\n--- UDEMY ---")
print(f"Total Courses: {len(udemy_df):,}")
print(f"Average Rating: {udemy_df['rating'].mean():.2f}/5.0")
print(f"Median Rating: {udemy_df['rating'].median():.2f}/5.0")
print(f"Average Duration: {udemy_df['duration_hours'].mean():.2f} hours")
print(f"Median Duration: {udemy_df['duration_hours'].median():.2f} hours")
print(f"Average Review Count: {udemy_df['review_count'].mean():,.0f}")
print(f"Median Review Count: {udemy_df['review_count'].median():,.0f}")
print(f"Average Lectures per Course: {udemy_df['lecture_count'].mean():.0f}")
print(f"Unique Instructors: {udemy_df['instructor'].nunique():,}")

print("\n--- COURSERA ---")
print(f"Total Courses: {len(coursera_df):,}")
print(f"Average Rating: {coursera_df['rating'].mean():.2f}/5.0")
print(f"Median Rating: {coursera_df['rating'].median():.2f}/5.0")
print(f"Average Review Count: {coursera_df['review_count'].mean():,.0f}")
print(f"Unique Partners: {coursera_df['partner'].nunique():,}")

print("\n" + "="*80)
print("TOPIC & SUBJECT ANALYSIS")
print("="*80)

print("\n--- TOP 15 MOST POPULAR TOPICS ON SKILLSHARE (by total students) ---")
skillshare_df['topic_keywords'] = skillshare_df['title'].str.lower()
topic_data = []
keywords = ['photography', 'design', 'illustration', 'procreate', 'watercolor', 'productivity', 
            'business', 'marketing', 'photoshop', 'illustrator', 'video', 'drawing', 'adobe',
            'python', 'web', 'data', 'graphic', 'social media', 'animation', 'writing']

for keyword in keywords:
    matching = skillshare_df[skillshare_df['topic_keywords'].str.contains(keyword, na=False)]
    if len(matching) > 0:
        topic_data.append({
            'topic': keyword.title(),
            'courses': len(matching),
            'total_students': matching['student_count'].sum(),
            'avg_students': matching['student_count'].mean()
        })

topic_df = pd.DataFrame(topic_data).sort_values('total_students', ascending=False).head(15)
for idx, row in topic_df.iterrows():
    print(f"{row['topic']:20} - {row['courses']:4} courses | {row['total_students']:12,.0f} total students | {row['avg_students']:8,.0f} avg")

print("\n--- TOP 15 SUBJECTS ON EDX (by courses offered) ---")
edx_subjects = edx_df['subject'].value_counts().head(15)
for subject, count in edx_subjects.items():
    print(f"{subject:40} - {count:4} courses")

print("\n--- TOP 20 MOST REVIEWED COURSE TOPICS ON UDEMY ---")
udemy_df['topic_main'] = udemy_df['title'].str.split(':').str[0].str.strip()
udemy_topics = udemy_df.groupby('topic_main').agg({
    'review_count': 'sum',
    'rating': 'mean',
    'title': 'count'
}).sort_values('review_count', ascending=False).head(20)
udemy_topics.columns = ['total_reviews', 'avg_rating', 'course_count']

for topic, row in udemy_topics.iterrows():
    if len(topic) > 50:
        topic = topic[:47] + '...'
    print(f"{topic:50} - {row['course_count']:4} courses | {row['total_reviews']:10,.0f} reviews | Rating: {row['avg_rating']:.2f}")

print("\n--- TOP 10 COURSERA PARTNERS (by courses offered) ---")
coursera_top_partners = coursera_df.groupby('partner').agg({
    'review_count': 'sum',
    'rating': 'mean',
    'course': 'count'
}).sort_values('course', ascending=False).head(10)
coursera_top_partners.columns = ['total_reviews', 'avg_rating', 'course_count']

for partner, row in coursera_top_partners.iterrows():
    print(f"{partner[:40]:40} - {row['course_count']:4} courses | {row['total_reviews']:10,.0f} reviews | Rating: {row['avg_rating']:.2f}")

print("\n" + "="*80)
print("INSTRUCTOR PERFORMANCE ANALYSIS")
print("="*80)

print("\n--- TOP 20 SKILLSHARE INSTRUCTORS (by total students) ---")
skillshare_instructors = skillshare_df.groupby('instructor').agg({
    'student_count': 'sum',
    'title': 'count',
    'duration_hours': 'mean'
}).sort_values('student_count', ascending=False).head(20)
skillshare_instructors.columns = ['total_students', 'course_count', 'avg_duration']

for idx, (instructor, row) in enumerate(skillshare_instructors.iterrows(), 1):
    print(f"{idx:2}. {instructor:30} - {row['total_students']:10,.0f} students | {row['course_count']:3} courses | {row['avg_duration']:.1f}h avg")

print("\n--- TOP 20 UDEMY INSTRUCTORS (by total reviews) ---")
udemy_instructors = udemy_df.groupby('instructor').agg({
    'review_count': 'sum',
    'rating': 'mean',
    'title': 'count',
    'duration_hours': 'mean'
}).sort_values('review_count', ascending=False).head(20)
udemy_instructors.columns = ['total_reviews', 'avg_rating', 'course_count', 'avg_duration']

for idx, (instructor, row) in enumerate(udemy_instructors.iterrows(), 1):
    print(f"{idx:2}. {instructor:40} - {row['total_reviews']:10,.0f} reviews | Rating: {row['avg_rating']:.2f} | {row['course_count']:3} courses")

print("\n--- TOP 15 EDX INSTITUTIONS (by courses offered) ---")
edx_institutions = edx_df.groupby('institution').agg({
    'title': 'count'
}).sort_values('title', ascending=False).head(15)
edx_institutions.columns = ['course_count']

for idx, (institution, row) in enumerate(edx_institutions.iterrows(), 1):
    print(f"{idx:2}. {institution[:50]:50} - {row['course_count']:3} courses")

print("\n--- TOP 15 COURSERA PARTNERS (by total reviews) ---")
coursera_partners = coursera_df.groupby('partner').agg({
    'review_count': 'sum',
    'rating': 'mean',
    'course': 'count'
}).sort_values('review_count', ascending=False).head(15)
coursera_partners.columns = ['total_reviews', 'avg_rating', 'course_count']

for idx, (partner, row) in enumerate(coursera_partners.iterrows(), 1):
    print(f"{idx:2}. {partner[:40]:40} - {row['total_reviews']:10,.0f} reviews | Rating: {row['avg_rating']:.2f} | {row['course_count']:3} courses")

print("\n" + "="*80)
print("DURATION & ENGAGEMENT ANALYSIS")
print("="*80)

print("\n--- SKILLSHARE: Duration vs Student Engagement ---")
duration_ranges = [
    (0, 1, '0-1 hours'),
    (1, 2, '1-2 hours'),
    (2, 5, '2-5 hours'),
    (5, 10, '5-10 hours'),
    (10, 100, '10+ hours')
]

for min_dur, max_dur, label in duration_ranges:
    subset = skillshare_df[(skillshare_df['duration_hours'] >= min_dur) & 
                           (skillshare_df['duration_hours'] < max_dur)]
    if len(subset) > 0:
        print(f"{label:15} - {len(subset):5} courses | Avg Students: {subset['student_count'].mean():8,.0f}")

print("\n--- UDEMY: Duration vs Reviews & Ratings ---")
for min_dur, max_dur, label in duration_ranges:
    subset = udemy_df[(udemy_df['duration_hours'] >= min_dur) & 
                      (udemy_df['duration_hours'] < max_dur)]
    if len(subset) > 0:
        print(f"{label:15} - {len(subset):5} courses | Avg Rating: {subset['rating'].mean():.2f} | Avg Reviews: {subset['review_count'].mean():8,.0f}")

print("\n--- UDEMY: Lecture Count Analysis ---")
lecture_ranges = [
    (0, 50, '0-50 lectures'),
    (50, 100, '50-100 lectures'),
    (100, 200, '100-200 lectures'),
    (200, 500, '200-500 lectures'),
    (500, 1000, '500+ lectures')
]

for min_lec, max_lec, label in lecture_ranges:
    subset = udemy_df[(udemy_df['lecture_count'] >= min_lec) & 
                      (udemy_df['lecture_count'] < max_lec)]
    if len(subset) > 0:
        print(f"{label:18} - {len(subset):5} courses | Avg Rating: {subset['rating'].mean():.2f} | Avg Reviews: {subset['review_count'].mean():8,.0f}")

print("\n" + "="*80)
print("RATING DISTRIBUTION ANALYSIS")
print("="*80)

print("\n--- UDEMY Rating Distribution ---")
udemy_df['rating_range'] = pd.cut(udemy_df['rating'], bins=[0, 3.0, 3.5, 4.0, 4.5, 5.0], 
                                   labels=['<3.0', '3.0-3.5', '3.5-4.0', '4.0-4.5', '4.5-5.0'])
udemy_rating_dist = udemy_df['rating_range'].value_counts().sort_index(ascending=False)
for rating, count in udemy_rating_dist.items():
    pct = (count / len(udemy_df)) * 100
    print(f"{rating:10} - {count:6} courses ({pct:5.2f}%)")

print("\n--- COURSERA Rating Distribution ---")
coursera_df['rating_range'] = pd.cut(coursera_df['rating'], bins=[0, 3.0, 3.5, 4.0, 4.5, 5.0], 
                                      labels=['<3.0', '3.0-3.5', '3.5-4.0', '4.0-4.5', '4.5-5.0'])
coursera_rating_dist = coursera_df['rating_range'].value_counts().sort_index(ascending=False)
for rating, count in coursera_rating_dist.items():
    pct = (count / len(coursera_df)) * 100
    print(f"{rating:10} - {count:6} courses ({pct:5.2f}%)")

print("\n" + "="*80)
print("LEVEL/DIFFICULTY ANALYSIS")
print("="*80)

print("\n--- EDX Course Levels ---")
edx_levels = edx_df['level'].value_counts()
for level, count in edx_levels.items():
    pct = (count / len(edx_df)) * 100
    print(f"{level:15} - {count:4} courses ({pct:5.2f}%)")

print("\n--- UDEMY Course Levels ---")
udemy_levels = udemy_df['level'].value_counts()
for level, count in udemy_levels.items():
    pct = (count / len(udemy_df)) * 100
    avg_rating = udemy_df[udemy_df['level'] == level]['rating'].mean()
    avg_reviews = udemy_df[udemy_df['level'] == level]['review_count'].mean()
    print(f"{level:15} - {count:6} courses ({pct:5.2f}%) | Avg Rating: {avg_rating:.2f} | Avg Reviews: {avg_reviews:8,.0f}")

print("\n--- COURSERA Course Levels ---")
coursera_levels = coursera_df['level'].value_counts()
for level, count in coursera_levels.items():
    pct = (count / len(coursera_df)) * 100
    avg_rating = coursera_df[coursera_df['level'] == level]['rating'].mean()
    print(f"{level:15} - {count:4} courses ({pct:5.2f}%) | Avg Rating: {avg_rating:.2f}")

print("\n" + "="*80)
print("CREATING VISUALIZATIONS")
print("="*80)

fig = plt.figure(figsize=(20, 24))

plt.subplot(4, 3, 1)
platform_counts = pd.Series({
    'Skillshare': len(skillshare_df),
    'edX': len(edx_df),
    'Udemy': len(udemy_df),
    'Coursera': len(coursera_df)
})
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
plt.bar(platform_counts.index, platform_counts.values, color=colors)
plt.title('Total Courses by Platform', fontsize=14, fontweight='bold')
plt.ylabel('Number of Courses')
for i, v in enumerate(platform_counts.values):
    plt.text(i, v, f'{v:,}', ha='center', va='bottom', fontweight='bold')

plt.subplot(4, 3, 2)
rating_data = {
    'Udemy': udemy_df['rating'].mean(),
    'Coursera': coursera_df['rating'].mean()
}
plt.bar(rating_data.keys(), rating_data.values(), color=['#45B7D1', '#96CEB4'])
plt.title('Average Rating by Platform', fontsize=14, fontweight='bold')
plt.ylabel('Average Rating (out of 5.0)')
plt.ylim(4.0, 5.0)
for i, (k, v) in enumerate(rating_data.items()):
    plt.text(i, v, f'{v:.2f}', ha='center', va='bottom', fontweight='bold')

plt.subplot(4, 3, 3)
top_topics = topic_df.head(10)
plt.barh(range(len(top_topics)), top_topics['total_students'].values, color='#FF6B6B')
plt.yticks(range(len(top_topics)), top_topics['topic'].values)
plt.title('Top 10 Skillshare Topics by Total Students', fontsize=14, fontweight='bold')
plt.xlabel('Total Students')
plt.gca().invert_yaxis()

plt.subplot(4, 3, 4)
top_instructors = skillshare_instructors.head(10)
plt.barh(range(len(top_instructors)), top_instructors['total_students'].values, color='#FFB6B9')
plt.yticks(range(len(top_instructors)), [name[:25] for name in top_instructors.index])
plt.title('Top 10 Skillshare Instructors', fontsize=14, fontweight='bold')
plt.xlabel('Total Students')
plt.gca().invert_yaxis()

plt.subplot(4, 3, 5)
duration_labels = [label for _, _, label in duration_ranges]
duration_counts = []
for min_dur, max_dur, label in duration_ranges:
    count = len(skillshare_df[(skillshare_df['duration_hours'] >= min_dur) & 
                              (skillshare_df['duration_hours'] < max_dur)])
    duration_counts.append(count)
plt.bar(duration_labels, duration_counts, color='#A8E6CF')
plt.title('Skillshare Course Duration Distribution', fontsize=14, fontweight='bold')
plt.ylabel('Number of Courses')
plt.xticks(rotation=45, ha='right')

plt.subplot(4, 3, 6)
top_edx_subjects = edx_subjects.head(10)
plt.barh(range(len(top_edx_subjects)), top_edx_subjects.values, color='#4ECDC4')
plt.yticks(range(len(top_edx_subjects)), [s[:30] for s in top_edx_subjects.index])
plt.title('Top 10 edX Subjects', fontsize=14, fontweight='bold')
plt.xlabel('Number of Courses')
plt.gca().invert_yaxis()

plt.subplot(4, 3, 7)
udemy_rating_counts = udemy_rating_dist.values
udemy_rating_labels = udemy_rating_dist.index
plt.bar(range(len(udemy_rating_labels)), udemy_rating_counts, color='#FFD93D')
plt.xticks(range(len(udemy_rating_labels)), udemy_rating_labels, rotation=45)
plt.title('Udemy Rating Distribution', fontsize=14, fontweight='bold')
plt.ylabel('Number of Courses')

plt.subplot(4, 3, 8)
top_udemy_instructors = udemy_instructors.head(10)
plt.barh(range(len(top_udemy_instructors)), top_udemy_instructors['total_reviews'].values, color='#45B7D1')
plt.yticks(range(len(top_udemy_instructors)), [name[:25] for name in top_udemy_instructors.index])
plt.title('Top 10 Udemy Instructors by Reviews', fontsize=14, fontweight='bold')
plt.xlabel('Total Reviews')
plt.gca().invert_yaxis()

plt.subplot(4, 3, 9)
udemy_level_counts = udemy_levels.values
udemy_level_labels = udemy_levels.index
plt.bar(range(len(udemy_level_labels)), udemy_level_counts, color='#C7CEEA')
plt.xticks(range(len(udemy_level_labels)), udemy_level_labels, rotation=45, ha='right')
plt.title('Udemy Course Level Distribution', fontsize=14, fontweight='bold')
plt.ylabel('Number of Courses')

plt.subplot(4, 3, 10)
top_coursera_partners = coursera_partners.head(8)
plt.barh(range(len(top_coursera_partners)), top_coursera_partners['total_reviews'].values, color='#96CEB4')
plt.yticks(range(len(top_coursera_partners)), [name[:30] for name in top_coursera_partners.index])
plt.title('Top Coursera Partners by Reviews', fontsize=14, fontweight='bold')
plt.xlabel('Total Reviews')
plt.gca().invert_yaxis()

plt.subplot(4, 3, 11)
lecture_labels = [label for _, _, label in lecture_ranges]
lecture_counts = []
for min_lec, max_lec, label in lecture_ranges:
    count = len(udemy_df[(udemy_df['lecture_count'] >= min_lec) & 
                         (udemy_df['lecture_count'] < max_lec)])
    lecture_counts.append(count)
plt.bar(lecture_labels, lecture_counts, color='#FECA57')
plt.title('Udemy Lecture Count Distribution', fontsize=14, fontweight='bold')
plt.ylabel('Number of Courses')
plt.xticks(rotation=45, ha='right')

plt.subplot(4, 3, 12)
coursera_level_counts = coursera_levels.values
coursera_level_labels = coursera_levels.index
plt.bar(range(len(coursera_level_labels)), coursera_level_counts, color='#B8E994')
plt.xticks(range(len(coursera_level_labels)), coursera_level_labels, rotation=45, ha='right')
plt.title('Coursera Course Level Distribution', fontsize=14, fontweight='bold')
plt.ylabel('Number of Courses')

plt.tight_layout()
plt.savefig('platform_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: platform_analysis.png")

fig2 = plt.figure(figsize=(18, 10))

plt.subplot(2, 3, 1)
skillshare_valid = skillshare_df.dropna(subset=['duration_hours', 'student_count'])
plt.scatter(skillshare_valid['duration_hours'], skillshare_valid['student_count'], 
           alpha=0.3, c='#FF6B6B', s=30)
plt.xlabel('Course Duration (hours)')
plt.ylabel('Student Count')
plt.title('Skillshare: Duration vs Students', fontsize=14, fontweight='bold')
plt.yscale('log')

plt.subplot(2, 3, 2)
udemy_valid = udemy_df.dropna(subset=['duration_hours', 'review_count'])
plt.scatter(udemy_valid['duration_hours'], udemy_valid['review_count'], 
           alpha=0.2, c='#45B7D1', s=20)
plt.xlabel('Course Duration (hours)')
plt.ylabel('Review Count')
plt.title('Udemy: Duration vs Reviews', fontsize=14, fontweight='bold')
plt.yscale('log')

plt.subplot(2, 3, 3)
udemy_valid2 = udemy_df.dropna(subset=['rating', 'review_count'])
plt.scatter(udemy_valid2['rating'], udemy_valid2['review_count'], 
           alpha=0.2, c='#FFD93D', s=20)
plt.xlabel('Rating')
plt.ylabel('Review Count')
plt.title('Udemy: Rating vs Reviews', fontsize=14, fontweight='bold')
plt.yscale('log')

plt.subplot(2, 3, 4)
skillshare_top_20 = skillshare_instructors.head(20)
x_pos = range(len(skillshare_top_20))
plt.bar(x_pos, skillshare_top_20['total_students'].values, color='#FF6B6B', alpha=0.7)
plt.xlabel('Instructor Rank')
plt.ylabel('Total Students')
plt.title('Top 20 Skillshare Instructors', fontsize=14, fontweight='bold')

plt.subplot(2, 3, 5)
udemy_top_20 = udemy_instructors.head(20)
x_pos = range(len(udemy_top_20))
plt.bar(x_pos, udemy_top_20['total_reviews'].values, color='#45B7D1', alpha=0.7)
plt.xlabel('Instructor Rank')
plt.ylabel('Total Reviews')
plt.title('Top 20 Udemy Instructors', fontsize=14, fontweight='bold')

plt.subplot(2, 3, 6)
platform_ratings = [udemy_df['rating'], coursera_df['rating']]
platform_labels = ['Udemy', 'Coursera']
plt.boxplot(platform_ratings, labels=platform_labels)
plt.ylabel('Rating')
plt.title('Rating Distribution by Platform', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('detailed_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: detailed_analysis.png")

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nGenerated Files:")
print("  • platform_analysis.png - 12 comprehensive charts")
print("  • detailed_analysis.png - 6 detailed scatter plots and distributions")
print("\n" + "="*80)
