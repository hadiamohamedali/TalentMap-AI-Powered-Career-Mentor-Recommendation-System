import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import MinMaxScaler

class TalentRecommender:
    def __init__(self, csv_path):
        self.data = pd.read_csv(csv_path)
        
       
        self.features = [
            'math_score', 'physics_score', 'biology_score', 'english_score', 'computer_score',
            'interest_programming', 'interest_ai', 'interest_business', 'interest_languages', 
            'interest_arts_design', 'interest_social_sciences', 'interest_environmental_science', 
            'interest_law', 'interest_research', 'skill_problem_solving', 
            'skill_logical_thinking', 'skill_communication', 'skill_creativity'
        ]
        
        
        self.scaler = MinMaxScaler()
        
        self.scaled_data = self.scaler.fit_transform(self.data[self.features])

    def get_top_recommendations(self, user_input):
        
        user_df = pd.DataFrame([user_input], columns=self.features)
        user_scaled = self.scaler.transform(user_df)
        
        
        similarities = cosine_similarity(user_scaled, self.scaled_data)[0]
        temp_df = self.data.copy()
        temp_df['similarity'] = similarities
        
        
        global_top3 = temp_df[temp_df['preferred_university_type'] == 'Global'].sort_values(by='similarity', ascending=False).head(3)
        
        
        egypt_top3 = temp_df[temp_df['preferred_university_type'] == 'Egyptian'].sort_values(by='similarity', ascending=False).head(3)
        
        return global_top3, egypt_top3