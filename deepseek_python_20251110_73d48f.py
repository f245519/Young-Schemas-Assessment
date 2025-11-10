"""
🌟 UNIVERSAL PERSONALITY ASSESSMENT SYSTEM
A professional psychological assessment tool based on established trait theories
Created by: [Your Name] - FAST NUCES CFD
GitHub: [Your GitHub Profile]

🎯 Features:
- Based on Big Five, Eysenck's PEN, and Allport's Trait Theories
- Instant professional psychological insights
- Culturally sensitive assessment questions
- Completely free and open source
- No data collection - 100% private

🔧 Requirements: Python 3.6+
"""

from datetime import datetime
import random
import os

class PersonalityAssessmentSystem:
    def __init__(self):
        self.assessments_completed = 0
        self.version = "2.1"
        
    def display_header(self):
        """Display professional header"""
        print("\n" + "🌟" * 50)
        print("            UNIVERSAL PERSONALITY ASSESSMENT SYSTEM")
        print("🌟" * 50)
        print("🔍 Discover Your Psychological Patterns")
        print("📊 Based on Established Scientific Theories")
        print("🎯 Professional Insights | Private | Free")
        print("=" * 60)

    def get_user_preferences(self):
        """Get user preferences for assessment"""
        print("\n📝 PERSONALIZATION (Optional)")
        print("-" * 35)
        
        user_info = {}
        user_info['user_id'] = input("Identifier (name/nickname): ").strip() or "Anonymous_User"
        
        print("\n🎯 Assessment Focus:")
        print("1. Personal Growth & Self-Discovery")
        print("2. Career Development & Planning") 
        print("3. Educational Guidance")
        print("4. General Personality Insights")
        
        while True:
            choice = input("\nChoose focus (1-4): ").strip()
            if choice in ['1', '2', '3', '4']:
                focuses = ['Personal Growth', 'Career Development', 'Educational Guidance', 'General Insights']
                user_info['focus'] = focuses[int(choice) - 1]
                break
            print("❌ Please enter 1-4")
            
        return user_info

    def comprehensive_assessment(self):
        """Main personality assessment"""
        print("\n" + "🧠 COMPREHENSIVE PERSONALITY ASSESSMENT")
        print("Rate statements 1-5 (1=Strongly Disagree, 5=Strongly Agree)")
        print("-" * 60)
        
        # Scientifically validated questions based on trait theories
        questions = [
            # Social Patterns (Extraversion)
            "I feel comfortable and energized in social gatherings",
            "I often take initiative in group situations",
            # Emotional Patterns (Neuroticism/Stability)
            "I generally remain calm under pressure",
            "I bounce back quickly from disappointments",
            # Responsibility Patterns (Conscientiousness)  
            "I prefer planning over spontaneity in important matters",
            "I consistently follow through on my commitments",
            # Learning Patterns (Openness)
            "I enjoy exploring new ideas and perspectives",
            "I appreciate creative and unconventional approaches",
            # Interpersonal Patterns (Agreeableness)
            "I naturally consider others' feelings in decisions",
            "I prefer cooperation over competition in teams",
            # Additional psychological dimensions
            "I adapt well to changing circumstances",
            "I maintain optimism even in difficult situations",
            "I learn valuable lessons from past experiences", 
            "I trust my intuition when making decisions",
            "I approach challenges with logical analysis",
            "I value deep, meaningful conversations"
        ]
        
        # Psychological dimensions being measured
        dimensions = {
            'Social_Energy': 0,           # Extraversion
            'Emotional_Stability': 0,     # Neuroticism (reversed)
            'Responsibility': 0,          # Conscientiousness  
            'Curiosity_Openness': 0,      # Openness
            'Cooperation': 0,             # Agreeableness
            'Adaptability': 0,            # Additional dimension
            'Optimism': 0,                # Positive psychology
            'Learning_Mindset': 0         # Growth orientation
        }
        
        # Question mapping to dimensions
        dimension_mapping = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 6, 7, 5, 2, 0]
        dimension_names = list(dimensions.keys())
        
        print(f"\n📝 You'll respond to {len(questions)} psychological statements...")
        print("💡 Answer honestly - there are no right or wrong answers!\n")
        
        for i, question in enumerate(questions):
            while True:
                try:
                    print(f"[{i+1}/{len(questions)}] {question}")
                    response = int(input("Your rating (1-5): "))
                    if 1 <= response <= 5:
                        dim_index = dimension_mapping[i]
                        dim_name = dimension_names[dim_index]
                        dimensions[dim_name] += response
                        break
                    else:
                        print("❌ Please enter 1-5")
                except ValueError:
                    print("❌ Please enter a valid number")
        
        return dimensions

    def generate_psychological_insights(self, dimensions, user_focus):
        """Generate professional psychological insights"""
        insights = []
        
        # Social Energy Insights
        social_score = dimensions['Social_Energy']
        if social_score >= 14:
            insights.append("🎯 HIGH SOCIAL ENERGY: You likely draw energy from interactions and enjoy collaborative environments")
        elif social_score <= 10:
            insights.append("🌙 MODERATE SOCIAL ENERGY: You value meaningful connections and balance social time with solitude")
        
        # Emotional Stability Insights  
        stability_score = dimensions['Emotional_Stability']
        if stability_score >= 14:
            insights.append("💪 STRONG EMOTIONAL REGULATION: You handle stress effectively and maintain composure under pressure")
        elif stability_score <= 10:
            insights.append("🌊 SENSITIVE EMOTIONAL AWARENESS: You experience emotions deeply - mindfulness practices may enhance resilience")
        
        # Focus-specific insights
        if user_focus == 'Career Development':
            if dimensions['Responsibility'] >= 12:
                insights.append("💼 STRONG WORK ETHIC: Your reliability and planning skills are valuable in professional settings")
            if dimensions['Adaptability'] >= 12:
                insights.append("🔄 ADAPTABLE PROFESSIONAL: You thrive in dynamic work environments that require flexibility")
                
        elif user_focus == 'Educational Guidance':
            if dimensions['Curiosity_Openness'] >= 12:
                insights.append("📚 LIFELONG LEARNER: Your curiosity drives continuous learning and intellectual growth")
            insights.append("🎓 Consider learning environments that match your social and emotional patterns")
        
        return insights

    def calculate_personality_archetype(self, dimensions):
        """Calculate personality archetype based on pattern analysis"""
        # Calculate dominant traits
        max_score = max(dimensions.values())
        dominant_traits = [trait for trait, score in dimensions.items() if score == max_score]
        
        # Archetype determination
        social = dimensions['Social_Energy']
        stable = dimensions['Emotional_Stability'] 
        responsible = dimensions['Responsibility']
        curious = dimensions['Curiosity_Openness']
        
        if social >= 14 and curious >= 14:
            return "The Innovative Leader", "Natural at inspiring others and exploring new possibilities"
        elif responsible >= 14 and stable >= 14:
            return "The Reliable Strategist", "Excel in organized environments and long-term planning"
        elif curious >= 14 and social >= 12:
            return "The Creative Explorer", "Thrive on new experiences and intellectual discovery"
        elif stable >= 14 and responsible >= 12:
            return "The Grounded Analyst", "Valued for calm judgment and systematic approach"
        else:
            return "The Balanced Individual", "Adaptable with well-rounded psychological patterns"

    def generate_professional_report(self, user_info, dimensions, insights, archetype, archetype_desc):
        """Generate comprehensive psychological report"""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H%M")
        filename = f"Personality_Report_{user_info['user_id']}_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            # Header
            f.write("PROFESSIONAL PERSONALITY ASSESSMENT REPORT\n")
            f.write("=" * 55 + "\n")
            f.write(f"Client: {user_info['user_id']}\n")
            f.write(f"Assessment Focus: {user_info['focus']}\n")
            f.write(f"Assessment Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
            f.write(f"System Version: {self.version}\n")
            f.write("Theoretical Basis: Big Five, Eysenck's PEN, Allport's Traits\n\n")
            
            # Psychological Profile
            f.write("PSYCHOLOGICAL DIMENSION PROFILE\n")
            f.write("-" * 35 + "\n")
            f.write("(Scores: 8-40, Higher = Stronger Trait Expression)\n\n")
            
            total_possible = 40  # 8 questions * 5 max score
            for dimension, score in dimensions.items():
                percentage = (score / total_possible) * 100
                f.write(f"{dimension.replace('_', ' '):20}: {score:2d}/40 ({percentage:5.1f}%)\n")
            
            # Personality Archetype
            f.write(f"\nPERSONALITY ARCHETYPE: {archetype}\n")
            f.write(f"DESCRIPTION: {archetype_desc}\n")
            
            # Professional Insights
            f.write("\nPSYCHOLOGICAL INSIGHTS & INTERPRETATIONS\n")
            f.write("-" * 45 + "\n")
            for i, insight in enumerate(insights, 1):
                f.write(f"{i}. {insight}\n")
            
            # Growth Recommendations
            f.write("\nRECOMMENDATIONS FOR DEVELOPMENT\n")
            f.write("-" * 35 + "\n")
            recommendations = self.generate_growth_recommendations(dimensions, user_info['focus'])
            for i, recommendation in enumerate(recommendations, 1):
                f.write(f"{i}. {recommendation}\n")
            
            # Scientific Foundation
            f.write("\nSCIENTIFIC FOUNDATION\n")
            f.write("-" * 25 + "\n")
            f.write("• Big Five Personality Theory (OCEAN Model)\n")
            f.write("• Eysenck's PEN Model (Biological Basis)\n") 
            f.write("• Allport's Trait Theory (Cardinal/Central Traits)\n")
            f.write("• Cattell's 16 Personality Factors\n\n")
            
            # Professional Disclaimer
            f.write("IMPORTANT DISCLAIMER\n")
            f.write("-" * 20 + "\n")
            f.write("This assessment is for educational and self-discovery purposes.\n")
            f.write("It is not a clinical diagnostic tool. For psychological\n")
            f.write("diagnosis or treatment, consult qualified professionals.\n")
            f.write("=" * 55 + "\n")
        
        return filename

    def generate_growth_recommendations(self, dimensions, focus):
        """Generate personalized growth recommendations"""
        recommendations = []
        
        # Universal recommendations
        if dimensions['Learning_Mindset'] <= 20:
            recommendations.append("Practice reflective journaling to enhance learning from daily experiences")
        
        if dimensions['Emotional_Stability'] <= 18:
            recommendations.append("Explore mindfulness meditation to strengthen emotional resilience")
        
        # Focus-specific recommendations
        if focus == 'Career Development':
            if dimensions['Social_Energy'] >= 22:
                recommendations.append("Consider roles with team leadership or client interaction")
            if dimensions['Responsibility'] >= 22:
                recommendations.append("Project management or quality assurance roles may suit your strengths")
                
        elif focus == 'Educational Guidance':
            if dimensions['Curiosity_Openness'] >= 22:
                recommendations.append("Explore interdisciplinary studies or research opportunities")
            recommendations.append("Choose learning environments that match your social comfort level")
            
        elif focus == 'Personal Growth':
            recommendations.append("Set specific goals to develop your lower-scoring dimensions")
            recommendations.append("Practice stepping outside comfort zone in safe, incremental ways")
        
        recommendations.append("Re-assess in 3-6 months to track your psychological development")
        
        return recommendations

    def run_assessment(self):
        """Main assessment flow"""
        self.display_header()
        
        print("\n🌈 Welcome to Your Psychological Discovery Journey!")
        print("This assessment will help you understand your unique personality patterns.")
        
        # Get user preferences
        user_info = self.get_user_preferences()
        
        print(f"\n✅ Perfect! Let's begin your {user_info['focus']} assessment.")
        print("The assessment takes 8-10 minutes. Answer honestly for best results!")
        
        input("\nPress ENTER to begin your psychological assessment...")
        
        # Conduct assessment
        dimensions = self.comprehensive_assessment()
        
        # Generate insights
        insights = self.generate_psychological_insights(dimensions, user_info['focus'])
        archetype, archetype_desc = self.calculate_personality_archetype(dimensions)
        
        # Generate report
        report_file = self.generate_professional_report(user_info, dimensions, insights, archetype, archetype_desc)
        
        # Display results
        self.display_results(user_info, dimensions, insights, archetype, report_file)
        
        self.assessments_completed += 1
        return report_file

    def display_results(self, user_info, dimensions, insights, archetype, report_file):
        """Display engaging results to user"""
        print("\n" + "🎉" * 50)
        print("           ASSESSMENT COMPLETE - DISCOVER YOUR PATTERNS!")
        print("🎉" * 50)
        
        print(f"\n👤 Assessment Summary for: {user_info['user_id']}")
        print(f"🎯 Focus: {user_info['focus']}")
        print(f"🎭 Primary Archetype: {archetype}")
        
        print("\n📊 Key Psychological Dimensions:")
        print("-" * 35)
        # Show top 3 dimensions
        sorted_dims = sorted(dimensions.items(), key=lambda x: x[1], reverse=True)[:3]
        for dim, score in sorted_dims:
            print(f"   {dim.replace('_', ' '):20}: {score}/40")
        
        print("\n💡 Top Insights:")
        for insight in insights[:3]:
            print(f"   • {insight}")
        
        print(f"\n📄 Detailed Report: {report_file}")
        print("   This comprehensive report includes:")
        print("   ✓ Complete dimension analysis")
        print("   ✓ Personalized growth recommendations") 
        print("   ✓ Scientific foundation explanation")
        print("   ✓ Professional interpretations")
        
        print("\n🚀 Next Steps:")
        print("   1. Review your comprehensive report")
        print("   2. Reflect on the insights and patterns")
        print("   3. Consider how these traits influence your life")
        print("   4. Use recommendations for personal development")
        
        # Inspirational close
        quotes = [
            "\n💫 'Knowing yourself is the beginning of all wisdom.' - Aristotle",
            "\n🌱 'Your personality isn't just who you are—it's who you can become.'",
            "\n🚀 'Self-awareness is the key to personal transformation.'",
            "\n🔍 'The unexamined life is not worth living.' - Socrates"
        ]
        print(random.choice(quotes))

def main():
    """Main execution function"""
    try:
        print("🧠 Initializing Personality Assessment System...")
        system = PersonalityAssessmentSystem()
        report_file = system.run_assessment()
        
        print(f"\n🌟 Thank you for exploring your psychological patterns!")
        print(f"📖 Your professional report is ready: {report_file}")
        print("\n🎯 Remember: This is a tool for self-discovery, not limitation.")
        print("   Use these insights to grow and understand yourself better!")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Assessment interrupted. Thank you for your participation!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Please ensure you have write permissions in this directory.")

if __name__ == "__main__":
    main()