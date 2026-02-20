# PlantUML Architecture Diagrams for Research Paper

## Overview

This directory contains professional PlantUML diagrams suitable for academic research papers, following IEEE/ACM conference and journal standards.

## Available Diagrams

### 1. **architecture_diagram.puml** - Comprehensive System Architecture
- **Purpose**: Complete system overview with all components
- **Style**: Detailed, color-coded layers
- **Best for**: Journal papers, technical reports, thesis
- **Includes**: 
  - Three-tier architecture (Input, Processing, Output)
  - Component details and annotations
  - Performance metrics
  - Data flow connections

### 2. **architecture_compact.puml** - Compact Architecture (IEEE/ACM Style)
- **Purpose**: Space-efficient diagram for conference papers
- **Style**: Minimalist, black & white friendly
- **Best for**: IEEE/ACM conferences (2-column format)
- **Includes**:
  - Three-tier simplified view
  - Mathematical notation (T₁, T₂, T₃)
  - Performance metrics in legend
  - Compact layout

### 3. **architecture_detailed.puml** - Detailed Component Architecture
- **Purpose**: In-depth component view with mathematical formulations
- **Style**: Academic with mathematical notation
- **Best for**: Technical sections, algorithm descriptions
- **Includes**:
  - Mathematical notation (∈, ℝ, argmax, etc.)
  - Complexity analysis
  - Detailed data transformations
  - Component functions

### 4. **sequence_diagram.puml** - Processing Workflow
- **Purpose**: Show temporal sequence of operations
- **Style**: UML sequence diagram
- **Best for**: Methodology sections, workflow descriptions
- **Includes**:
  - Step-by-step processing flow
  - Timing information
  - Component interactions
  - Loop structures

## How to Use

### Online Rendering (Easiest)

1. **PlantUML Online Editor**
   - Visit: http://www.plantuml.com/plantuml/uml/
   - Copy and paste the .puml file content
   - Download as PNG, SVG, or PDF

2. **PlantText**
   - Visit: https://www.planttext.com/
   - Paste code and generate diagram

### Local Rendering

#### Option 1: Using PlantUML JAR
```bash
# Install Java (if not already installed)
# Download plantuml.jar from https://plantuml.com/download

# Generate PNG
java -jar plantuml.jar architecture_diagram.puml

# Generate SVG (better for papers)
java -jar plantuml.jar -tsvg architecture_diagram.puml

# Generate PDF
java -jar plantuml.jar -tpdf architecture_diagram.puml
```

#### Option 2: Using VS Code Extension
```bash
# Install PlantUML extension in VS Code
# Extension ID: jebbs.plantuml

# Open .puml file
# Press Alt+D to preview
# Right-click → Export to PNG/SVG/PDF
```

#### Option 3: Using Python
```bash
pip install plantuml

# In Python:
from plantuml import PlantUML
server = PlantUML(url='http://www.plantuml.com/plantuml/img/')
server.processes_file('architecture_diagram.puml')
```

## Recommended Formats for Research Papers

### For IEEE/ACM Conferences
- **Format**: PDF or EPS (vector)
- **Diagram**: `architecture_compact.puml`
- **Resolution**: Vector (scalable)
- **Color**: Grayscale-friendly

### For Journals
- **Format**: PDF, SVG, or high-res PNG (300 DPI)
- **Diagram**: `architecture_diagram.puml` or `architecture_detailed.puml`
- **Resolution**: Vector preferred, or 300+ DPI
- **Color**: Full color acceptable

### For Thesis/Dissertation
- **Format**: PDF or SVG
- **Diagrams**: All diagrams (comprehensive coverage)
- **Resolution**: Vector
- **Color**: Full color

## Customization Tips

### Changing Colors
```plantuml
' Modify color codes in the diagram
rectangle "Component" #HEXCOLOR {
}

' Common academic colors:
' #E3F2FD - Light Blue
' #FFF3E0 - Light Orange
' #E8F5E9 - Light Green
' #F3E5F5 - Light Purple
```

### Adjusting Font Size
```plantuml
skinparam defaultFontSize 10  ' For compact diagrams
skinparam defaultFontSize 12  ' For larger diagrams
```

### Changing to Grayscale
```plantuml
skinparam monochrome true
```

### Adjusting Layout
```plantuml
skinparam linetype ortho    ' Orthogonal lines
skinparam linetype polyline ' Curved lines
```

## LaTeX Integration

### Using in LaTeX Document

```latex
\documentclass{IEEEtran}
\usepackage{graphicx}

\begin{document}

\begin{figure}[htbp]
\centering
\includegraphics[width=\columnwidth]{architecture_compact.pdf}
\caption{System Architecture of Kids Safety Content Analyzer}
\label{fig:architecture}
\end{figure}

As shown in Figure~\ref{fig:architecture}, the system consists of three tiers...

\end{document}
```

### For Two-Column Format
```latex
% Use \columnwidth for single column
\includegraphics[width=\columnwidth]{diagram.pdf}

% Use \textwidth for full width (spanning both columns)
\begin{figure*}[t]
\centering
\includegraphics[width=\textwidth]{architecture_diagram.pdf}
\caption{Comprehensive System Architecture}
\end{figure*}
```

## Mathematical Notation Reference

The diagrams use standard mathematical notation:

- **∈** : Element of (belongs to)
- **ℝ** : Real numbers
- **ℝⁿ** : n-dimensional real space
- **⊕** : Concatenation operator
- **argmax** : Argument of maximum
- **θ** : Model parameters
- **δ** : Decision function
- **τ** : Tokenization function
- **|·|** : Cardinality (size)

## Figure Captions for Papers

### Suggested Captions

**Figure 1 (Compact):**
```
System architecture of the AI-powered kids safety content analyzer, 
showing the three-tier design with input data sources, processing 
pipeline with toxic-bert classification, and age-based decision rules.
```

**Figure 2 (Detailed):**
```
Detailed component architecture with mathematical formulations. The 
system processes video content through BERT tokenization (τ), neural 
classification (f), risk aggregation (R), and age-specific thresholding 
(δ) to generate safety recommendations.
```

**Figure 3 (Sequence):**
```
Processing workflow showing the temporal sequence of operations from 
video input to CSV report generation. Each video undergoes content 
extraction, AI classification, and age-based rule application.
```

## Quality Checklist for Research Papers

- [ ] Diagram is vector format (PDF/SVG/EPS)
- [ ] Text is readable at publication size
- [ ] Colors are distinguishable in grayscale
- [ ] Mathematical notation is consistent with paper
- [ ] Legend/notation is included
- [ ] Figure caption is descriptive
- [ ] Referenced in paper text
- [ ] Meets journal/conference requirements

## Common Issues and Solutions

### Issue: Text too small
**Solution**: Increase `defaultFontSize` in skinparam

### Issue: Diagram too wide for column
**Solution**: Use `architecture_compact.puml` or adjust component sizes

### Issue: Colors don't print well
**Solution**: Add `skinparam monochrome true` or use grayscale-friendly colors

### Issue: Mathematical symbols not rendering
**Solution**: Ensure UTF-8 encoding and proper font support

## Export Commands Summary

```bash
# PNG (for preview)
java -jar plantuml.jar -tpng *.puml

# SVG (for web/editing)
java -jar plantuml.jar -tsvg *.puml

# PDF (for papers)
java -jar plantuml.jar -tpdf *.puml

# EPS (for LaTeX)
java -jar plantuml.jar -teps *.puml

# All formats
java -jar plantuml.jar -tpng -tsvg -tpdf *.puml
```

## Citation

If you use these diagrams in your research, please cite:

```bibtex
@software{kids_safety_analyzer,
  title={Kids Safety Content Analyzer: AI-Powered Age-Appropriate Video Classification},
  author={Your Name},
  year={2024},
  note={System architecture diagrams created with PlantUML}
}
```

## Resources

- **PlantUML Official**: https://plantuml.com/
- **PlantUML Guide**: https://plantuml.com/guide
- **Online Editor**: http://www.plantuml.com/plantuml/
- **VS Code Extension**: https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml

## Support

For questions or customization requests, refer to:
- PlantUML documentation: https://plantuml.com/
- PlantUML forum: https://forum.plantuml.net/
