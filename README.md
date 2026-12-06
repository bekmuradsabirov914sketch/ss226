# Urban Growth & Density Analyzer (`urban-growth-analyzer`)

A lightweight open-source Python CLI tool for urban planning students and researchers to estimate city population growth, population density, and infrastructure demand over time.

## Features
- **Population Projection:** Calculates future urban population using compound annual growth rates.
- **Density Analysis:** Computes population density ($\text{people/km}^2$) and classifies urban pressure levels.
- **Infrastructure Estimation:** Estimates additional housing units and daily public transit trips needed for new residents.

## Quick Start
1. Clone the repository:
   ```bash
   git clone [https://github.com/bekmuradsabirov914sketch/ss226.git](https://github.com/bekmuradsabirov914sketch/ss226.git)
   cd ss226
   python analyzer.py
   --- Urbanization Projection Report (10 Years) ---
Current Population  : 500,000
Projected Population: 640,042 (+140,042)
Urban Area          : 120.0 km²
Current Density     : 4,166.7 people/km²
Projected Density   : 5,333.7 people/km² [High Density (Compact City)]
Est. New Housing    : ~40,012 units
Est. Extra Transit  : ~252,076 daily trips

