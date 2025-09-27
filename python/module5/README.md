## Assignment Overview
You'll be working with geographic data, storing it in a SQLite database, and creating a web-based map visualization.

## Step-by-Step Process:

### 1. Setup
- Download the code from www.py4e.com/code3/opengeo.zip
- Unzip the files
- You should find: `geoload.py`, `geodump.py`, `where.html`, and `where.data`

### 2. Add Your Location
- Edit the `where.data` file
- Add an address near where you live (but don't reveal your exact location for privacy)
- This could be a nearby landmark, university, shopping center, etc.

### 3. Run the Programs
**First:** Run `geoload.py`
- This will read all addresses from `where.data` (including your new one)
- It will look up geographic coordinates using a geocoding service
- Creates/updates the `geodata.sqlite` database
- **Take Screenshot #1** of this program's output showing your added location

**Second:** Run `geodump.py` 
- This reads from the SQLite database
- Generates `where.js` with the geographic data in JavaScript format
- **Take Screenshot #2** of this program's output showing your added location

### 4. View the Map
- Open `where.html` in a web browser
- Zoom into the location you added
- Make sure you can see the "About the map" section with the timestamp
- **Take Screenshot #3** of the zoomed map showing your location and the timestamp

## Key Points for Success:
- Make sure your added location appears in all three screenshots
- Keep image files under 1MB each (PNG or JPG format recommended)
- The assignment is worth 10 points total (3 from instructor + up to 4 from peers + 1 point each for grading 3-5 peer submissions)

## Tips:
- Test each program step by step
- If `geoload.py` fails on any address, check that the addresses in `where.data` are valid and properly formatted
- The geocoding service may have rate limits, so the program might pause between lookups
- Make sure your browser can load local HTML files to view the map

This is a practical way to see how geographic data flows from text addresses → database storage → web visualization. Good luck with your assignment! Let me know if you need help with any specific part of the process.