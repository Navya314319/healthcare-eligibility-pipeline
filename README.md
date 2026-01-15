## Healthcare Eligibility Pipeline

This project demonstrates a configuration-driven data ingestion pipeline that processes
eligibility files from multiple healthcare partners with different file formats and produces
a single standardized output dataset.

### How to Run
1. Install dependencies:
   pip3 install pandas
2. Run the pipeline:
   python3 pipeline.py

The pipeline will generate a file called `final_output.csv`.

### Adding a New Partner
To onboard a new partner:
1. Place the partner file in the `data/` directory
2. Add a new configuration entry in `config.py` with:
   - File path
   - Delimiter
   - Column mapping
   - Partner code

No changes to the pipeline logic are required.
