"""
PDF Generator for Theory Report
Generates comprehensive theory analysis PDF
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from datetime import datetime
import os

class TheoryPDFGenerator:
    def __init__(self, filename="theory_report.pdf"):
        self.filename = filename
        self.styles = getSampleStyleSheet()
        self.custom_styles()
        
    def custom_styles(self):
        """Create custom paragraph styles"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1E88E5'),
            spaceAfter=30,
            alignment=TA_CENTER
        ))
        
        # Question style
        self.styles.add(ParagraphStyle(
            name='Question',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#424242'),
            spaceBefore=12,
            spaceAfter=6,
            leftIndent=0,
            bulletIndent=0
        ))
        
        # Answer style
        self.styles.add(ParagraphStyle(
            name='Answer',
            parent=self.styles['BodyText'],
            fontSize=11,
            leftIndent=20,
            rightIndent=20,
            spaceBefore=6,
            spaceAfter=12,
            alignment=TA_JUSTIFY,
            leading=14
        ))
    
    def get_theory_content(self):
        """Return comprehensive theory content"""
        return {
            "Part 1: Short Answer Questions": {
                "Q1: Explain how AI-driven code generation tools reduce development time. What are their limitations?": 
                """AI-driven code generation tools fundamentally transform software development by acting as intelligent coding assistants. These tools leverage large language models trained on vast repositories of code to provide context-aware suggestions.

                Time Reduction Mechanisms:
                1. Autocomplete on Steroids: Unlike traditional IDEs that complete single words, AI tools predict entire functions, classes, and complex logic blocks based on comments or partial code.
                
                2. Boilerplate Elimination: Developers spend up to 30% of their time writing repetitive code. AI tools instantly generate common patterns like CRUD operations, API endpoints, and data validation logic.
                
                3. API Discovery: Instead of searching documentation, developers receive real-time suggestions for library functions and their correct usage patterns.
                
                Critical Limitations:
                1. Security Vulnerabilities: AI may suggest code with known security flaws from its training data.
                2. License Contamination: Generated code might inadvertently reproduce copyrighted code.
                3. Context Misunderstanding: AI lacks deep understanding of business logic.
                4. Over-reliance Risk: Developers may lose problem-solving skills.""",
                
                "Q2: Compare supervised and unsupervised learning in automated bug detection":
                """Supervised Learning for Bug Detection:
                - Trains on labeled datasets where code samples are marked as 'buggy' or 'clean'
                - High accuracy (90-95%) for known bug patterns
                - Can classify bugs by type
                - Requires extensive labeled training data
                - Cannot detect novel bug types
                
                Unsupervised Learning for Bug Detection:
                - No labeled data required
                - Can discover previously unknown bug types
                - Higher false positive rate (15-30%)
                - Cannot specify bug types, only anomalies
                - Better for discovering new patterns""",
                
                "Q3: Why is bias mitigation critical in AI for UX personalization?":
                """Bias mitigation is critical because:
                1. Legal Compliance: GDPR and other regulations prohibit discrimination
                2. Business Impact: Biased systems alienate customer segments
                3. Ethical Responsibility: AI should provide fair service to all users
                4. Brand Reputation: Discrimination scandals destroy trust
                
                Without bias mitigation, AI systems may:
                - Exclude certain user groups
                - Reinforce stereotypes
                - Provide unequal service quality"""
            },
            
            "Part 2: Case Study Analysis": {
                "How does AIOps improve software deployment efficiency?":
                """AIOps improves deployment efficiency through:
                
                1. Predictive Failure Prevention: Analyzes patterns to predict failures before they occur
                2. Automated Remediation: Self-healing systems fix issues without human intervention
                3. Intelligent Resource Allocation: Optimizes infrastructure during deployments
                
                Example 1: Netflix's Kayenta platform:
                - Automatically analyzes canary deployments
                - Reduces deployment time from 4 hours to 30 minutes
                - Catches failed deployments 75% faster
                
                Example 2: Google's Borg system:
                - Uses ML for resource prediction
                - Improved utilization from 70% to 95%
                - Reduced deployment failures by 50%"""
            }
        }
    
    def generate_report(self, output_dir="docs/theory"):
        """Generate the PDF report"""
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, self.filename)
        
        doc = SimpleDocTemplate(
            filepath,
            pagesize=A4,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18,
        )
        
        # Build content
        story = []
        
        # Title Page
        story.append(Paragraph("AI in Software Engineering", self.styles['CustomTitle']))
        story.append(Spacer(1, 12))
        story.append(Paragraph("Theoretical Analysis Report", self.styles['Heading2']))
        story.append(Spacer(1, 12))
        story.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", self.styles['Normal']))
        story.append(PageBreak())
        
        # Add Questions and Answers
        content_dict = self.get_theory_content()
        for section, qa_pairs in content_dict.items():
            story.append(Paragraph(section, self.styles['Heading1']))
            story.append(Spacer(1, 12))
            
            for question, answer in qa_pairs.items():
                story.append(Paragraph(question, self.styles['Question']))
                story.append(Spacer(1, 6))
                story.append(Paragraph(answer, self.styles['Answer']))
                story.append(Spacer(1, 12))
            
            story.append(PageBreak())
        
        # Build PDF
        doc.build(story)
        print(f"✅ PDF Report generated successfully: {filepath}")
        print(f"📄 File size: {os.path.getsize(filepath) / 1024:.2f} KB")
        return filepath

def main():
    """Main execution"""
    print("="*50)
    print("Theory Report PDF Generator")
    print("="*50)
    
    generator = TheoryPDFGenerator()
    filepath = generator.generate_report()
    
    print(f"\n📚 Theory report has been generated!")
    print(f"📍 Location: {os.path.abspath(filepath)}")

if __name__ == "__main__":
    main()