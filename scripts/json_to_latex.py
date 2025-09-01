#!/usr/bin/env python3
"""
JSON to LaTeX Converter for CV Data
Reads JSON files and generates LaTeX commands for CV sections
"""

import json
import sys
import os
from pathlib import Path

def load_json_data(json_file):
    """Load JSON data from file"""
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File {json_file} not found")
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON in {json_file}: {e}")
        return None

def generate_personal_data_latex(data):
    """Generate LaTeX commands for personal data"""
    personal = data.get('personal', {})
    
    commands = []
    commands.append(f"\\newcommand{{\\cvname}}{{{personal.get('name', '')}}}")
    commands.append(f"\\newcommand{{\\cvbirth}}{{{personal.get('birth', '')}}}")
    commands.append(f"\\newcommand{{\\cvaddressus}}{{{personal.get('address_us', '')}}}")
    commands.append(f"\\newcommand{{\\cvaddressbr}}{{{personal.get('address_br', '')}}}")
    commands.append(f"\\newcommand{{\\cvphoneus}}{{{personal.get('phone_us', '')}}}")
    commands.append(f"\\newcommand{{\\cvphonebr}}{{{personal.get('phone_br', '')}}}")
    commands.append(f"\\newcommand{{\\cvemail}}{{{personal.get('email', '')}}}")
    commands.append(f"\\newcommand{{\\cvwebsite}}{{{personal.get('website', '')}}}")
    commands.append(f"\\newcommand{{\\cvlinkedin}}{{{personal.get('linkedin', '')}}}")
    
    return '\n'.join(commands)

def generate_education_latex(data, output_file):
    """Generate LaTeX for education section"""
    education = data.get('education', [])
    
    latex_lines = []
    for edu in education:
        start_period = edu.get('start_period', '')
        end_period = edu.get('end_period', '')
        end_note = edu.get('end_note', '')
        
        # Format period
        if end_note:
            # Remove parentheses from end_note if they exist
            clean_end_note = end_note.strip('()')
            period = f"\\textsc{{{start_period}}} - \\parbox[t]{{1.5cm}}{{\\centering \\textsc{{{end_period}}}\\\\ ({clean_end_note})}}"
        else:
            period = f"\\textsc{{{start_period}}} - \\textsc{{{end_period}}}"
        
        # Main line
        degree = edu.get('degree', '')
        institution = edu.get('institution', '')
        latex_lines.append(f"{period} & {degree}, \\normalsize\\textbf{{{institution}}} \\\\%")
        
        # Field
        field = edu.get('field', '')
        if field:
            latex_lines.append(f"& \\textsc{{{field}}} \\\\%")
        
        # Program (for PhD)
        program = edu.get('program', '')
        if program:
            latex_lines.append(f"& \\normalsize {program} \\\\%")
        
        # Thesis/Dissertation
        thesis = edu.get('thesis', '')
        thesis_url = edu.get('thesis_url', '')
        supervisor = edu.get('supervisor', '') or edu.get('advisor', '')
        
        if thesis:
            # Determine language from filename
            if 'pt' in output_file:
                thesis_label = "Dissertação"
            else:
                thesis_label = "Dissertation"
            
            if thesis_url:
                thesis_line = f"\\normalsize \\textsc{{{thesis_label}}}: \\href{{{thesis_url}}}{{{thesis}}}"
            else:
                thesis_line = f"\\normalsize \\textsc{{{thesis_label}}}: {thesis}"
            
            if supervisor:
                thesis_line += f" | \\small {supervisor}"
            
            latex_lines.append(f"& {thesis_line} \\\\%")
        
        # Ranking
        ranking = edu.get('ranking', '')
        if ranking:
            latex_lines.append(f"& {ranking} \\\\%")
        
        # GPA
        gpa = edu.get('gpa', '')
        if gpa:
            gpa_label = "GPA" if "out of" in gpa else "Média"
            latex_lines.append(f"& \\normalsize \\textsc{{{gpa_label}}}: {gpa} \\\\%")
    
    return '\n'.join(latex_lines)

def generate_work_latex(data, output_file):
    """Generate LaTeX for work experience section"""
    work = data.get('work_experience', [])
    
    latex_lines = []
    for job in work:
        start_period = job.get('start_period', '')
        end_period = job.get('end_period', '')
        position = job.get('position', '')
        company = job.get('company', '')
        company_url = job.get('company_url', '')
        description = job.get('description', '')
        
        # Format period
        period = f"\\textsc{{{start_period}}} - \\textsc{{{end_period}}}"
        
        # Position and company
        if company_url:
            company_line = f"\\href{{{company_url}}}{{{company}}}"
        else:
            company_line = company
        
        # Use language-neutral separator
        latex_lines.append(f"{period} & {position}, {company_line} \\\\%")
        
        # Description
        if description:
            latex_lines.append(f"& \\footnotesize{{{description}}} \\\\%")
    
    return '\n'.join(latex_lines)

def generate_awards_latex(data):
    """Generate LaTeX for scholarships/awards section"""
    scholarships = data.get('scholarships', [])
    
    latex_lines = []
    for award in scholarships:
        start_period = award.get('start_period', '')
        end_period = award.get('end_period', '')
        name = award.get('name', '')
        description = award.get('description', '')
        
        # Format period
        period = f"\\textsc{{{start_period}}} - \\textsc{{{end_period}}}"
        
        latex_lines.append(f"{period} & {name}\\\\%")
        
        if description:
            latex_lines.append(f"& \\footnotesize{{{description}}} \\\\%")
    
    return '\n'.join(latex_lines)

def generate_languages_latex(data):
    """Generate LaTeX for languages section"""
    languages = data.get('languages', [])
    
    latex_lines = []
    for lang in languages:
        language = lang.get('language', '')
        level = lang.get('level', '')
        latex_lines.append(f"\\textsc{{{language}}} & {level}\\\\%")
    
    return '\n'.join(latex_lines)

def generate_skills_latex(data):
    """Generate LaTeX for skills section"""
    skills = data.get('skills', [])
    
    latex_lines = []
    for skill in skills:
        level = skill.get('level', '')
        skills_list = skill.get('skills', '')
        latex_lines.append(f"{level} & \\textsc{{{skills_list}}} \\\\%")
    
    return '\n'.join(latex_lines)

def generate_bio_latex(data):
    """Generate LaTeX for bio section"""
    bio = data.get('bio', '')
    return bio

def generate_publications_latex(data, output_file):
    """Generate LaTeX for publications section"""
    research = data.get('research', {})
    publications = research.get('publications', [])
    
    if not publications:
        return ""
    
    latex_lines = []
    latex_lines.append("\\begin{itemize}[label={}]%")
    
    for pub in publications:
        title = pub.get('title', '')
        coauthor = pub.get('coauthor', '')
        venue = pub.get('venue', '')
        
        latex_lines.append(f"    \\item {title} \\\\%")
        if coauthor:
            latex_lines.append(f"        \\textbf{{{coauthor}}} \\\\%")
        if venue:
            latex_lines.append(f"        \\textit{{{venue}}}%")
    
    latex_lines.append("\\end{itemize}%")
    
    return '\n'.join(latex_lines)

def generate_working_papers_latex(data, output_file):
    """Generate LaTeX for working papers section"""
    research = data.get('research', {})
    working_papers = research.get('working_papers', [])
    
    if not working_papers:
        return ""
    
    latex_lines = []
    latex_lines.append("\\begin{itemize}%")
    
    for paper in working_papers:
        title = paper.get('title', '')
        url = paper.get('url', '')
        coauthor = paper.get('coauthor', '')
        
        # Determine link text based on language
        if 'pt' in output_file:
            link_text = "Link"
        else:
            link_text = "Webpage"
        
        if url:
            latex_lines.append(f"    \\item {title}. \\href{{{url}}}{{{link_text}}}%")
        else:
            latex_lines.append(f"    \\item {title}%")
        
        if coauthor:
            latex_lines.append(f" \\\\%")
            latex_lines.append(f"        \\textbf{{{coauthor}}}%")
        
        latex_lines.append("")
    
    latex_lines.append("\\end{itemize}%")
    
    return '\n'.join(latex_lines)

def generate_projects_latex(data, output_file):
    """Generate LaTeX for projects section"""
    projects = data.get('projects', [])
    
    if not projects:
        return ""
    
    latex_lines = []
    latex_lines.append("\\begin{itemize}[label={}]%")
    
    for project in projects:
        name = project.get('name', '')
        description = project.get('description', '')
        version = project.get('version', '')
        deployment_date = project.get('deployment_date', '')
        url = project.get('url', '')
        
        # Determine labels based on language
        if 'pt' in output_file:
            name_label = "Nome"
            desc_label = "Descrição"
            version_label = "Versão"
            date_label = "Data de Lançamento"
            link_label = "Link"
        else:
            name_label = "Name"
            desc_label = "Description"
            version_label = "Version"
            date_label = "Deployment Date"
            link_label = "Link"
        
        latex_lines.append(f"    \\item \\textbf{{{name_label}:}} \\texttt{{{name}}} \\\\%")
        latex_lines.append(f"        \\textbf{{{desc_label}:}} {description} \\\\%")
        if version:
            latex_lines.append(f"        \\textbf{{{version_label}:}} {version} \\\\%")
        if deployment_date:
            latex_lines.append(f"        \\textbf{{{date_label}:}} {deployment_date} \\\\%")
        if url:
            latex_lines.append(f"        \\textbf{{{link_label}:}} \\url{{{url}}}%")
    
    latex_lines.append("\\end{itemize}%")
    
    return '\n'.join(latex_lines)

def main():
    if len(sys.argv) != 3:
        print("Usage: python json_to_latex.py <json_file> <output_file>")
        sys.exit(1)
    
    json_file = sys.argv[1]
    output_file = sys.argv[2]
    
    # Load JSON data
    data = load_json_data(json_file)
    if data is None:
        sys.exit(1)
    
    # Generate LaTeX commands
    latex_content = []
    latex_content.append("% Auto-generated LaTeX commands from JSON data")
    latex_content.append("% Personal Data")
    latex_content.append(generate_personal_data_latex(data))
    latex_content.append("")
    latex_content.append("% Bio Data")
    latex_content.append(f"\\newcommand{{\\cvbio}}{{{generate_bio_latex(data)}}}")
    latex_content.append("")
    latex_content.append("% Education Data")
    latex_content.append(f"\\newcommand{{\\edudata}}{{%")
    latex_content.append(generate_education_latex(data, output_file))
    latex_content.append("}")
    latex_content.append("")
    latex_content.append("% Work Experience Data")
    latex_content.append(f"\\newcommand{{\\workdata}}{{%")
    latex_content.append(generate_work_latex(data, output_file))
    latex_content.append("}")
    latex_content.append("")
    latex_content.append("% Awards Data")
    latex_content.append(f"\\newcommand{{\\awardsdata}}{{%")
    latex_content.append(generate_awards_latex(data))
    latex_content.append("}")
    latex_content.append("")
    latex_content.append("% Languages Data")
    latex_content.append(f"\\newcommand{{\\languagesdata}}{{%")
    latex_content.append(generate_languages_latex(data))
    latex_content.append("}")
    latex_content.append("")
    latex_content.append("% Skills Data")
    latex_content.append(f"\\newcommand{{\\skillsdata}}{{%")
    latex_content.append(generate_skills_latex(data))
    latex_content.append("}")
    latex_content.append("")
    latex_content.append("% Publications Data")
    latex_content.append(f"\\newcommand{{\\publicationsdata}}{{%")
    latex_content.append(generate_publications_latex(data, output_file))
    latex_content.append("}")
    latex_content.append("")
    latex_content.append("% Working Papers Data")
    latex_content.append(f"\\newcommand{{\\workingpapersdata}}{{%")
    latex_content.append(generate_working_papers_latex(data, output_file))
    latex_content.append("}")
    latex_content.append("")
    latex_content.append("% Projects Data")
    latex_content.append(f"\\newcommand{{\\projectsdata}}{{%")
    latex_content.append(generate_projects_latex(data, output_file))
    latex_content.append("}")
    
    # Write to output file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(latex_content))
    
    print(f"Generated LaTeX commands in {output_file}")

if __name__ == "__main__":
    main()
