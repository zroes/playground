import datetime

# ---------------------------------------------------------
# RAW DATA (Do not change this)
# ---------------------------------------------------------
raw_logs = [
    "[INFO]    10/25/2023 14:30:00 - System startup complete",
    "[ERROR]   10/25/2023 14:31:05 - Connection timeout to DB",
    "[WARNING] 10/25/2023 14:32:15 - High memory usage detected",
    "[INFO]    10/25/2023 14:33:00 - Health check passed",
    "[ERROR]   10/26/2023 09:15:00 - Failed to write to disk",
]

# ---------------------------------------------------------
# YOUR TASK
# ---------------------------------------------------------
def parse_and_clean_logs(log_list):
    """
    1. Parse each string to extract: Level, Timestamp, Message.
    2. Filter OUT any logs that are '[INFO]'.
    3. Convert the Timestamp string '10/25/2023 14:30:00' 
       to ISO 8601 format '2023-10-25T14:30:00'.
    4. Return a list of dictionaries.
    
    Expected Structure of one item:
    {
        "level": "ERROR",
        "iso_time": "2023-10-25T14:31:05",
        "message": "Connection timeout to DB"
    }
    """
    cleaned_data = []
    for item in log_list:
        parts = item.split(" - ", 1)
        info, message = parts
        char_index = info.find(']')
        level = info[1:char_index]
        if level == "INFO": continue
        timestamp_string = info[char_index + 1:].lstrip()
        # print(timestamp_string)
        format_date_string = "%m/%d/%Y %H:%M:%S"
        datetime_string = datetime.datetime.strptime(timestamp_string, format_date_string)
        # %Y = Year, %m = Month, %d = Day, separated by dashes and a 'T'
        iso_string = datetime_string.strftime("%Y-%m-%dT%H:%M:%S")

        cleaned_data.append({
            "level": level,
            "iso_time": iso_string,
            "message": message
        })

    # print(cleaned_data)
    return cleaned_data

# ---------------------------------------------------------
# TEST AREA (Run this file to check your work)
# ---------------------------------------------------------
if __name__ == "__main__":
    result = parse_and_clean_logs(raw_logs)
    
    # Check 1: Did we filter out INFO? (Should be 3 logs left)
    assert len(result) == 3, f"Expected 3 logs, got {len(result)}"
    
    # Check 2: Check the first item's structure
    first_item = result[0]
    assert first_item['level'] == 'ERROR', f"Expected ERROR, got {first_item['level']}"
    assert first_item['message'] == 'Connection timeout to DB', "Message parsing incorrect"
    
    # Check 3: Date conversion check
    # Input was 10/25/2023, ISO should be 2023-10-25
    assert first_item['iso_time'] == '2023-10-25T14:31:05', f"Date format wrong: {first_item['iso_time']}"
    
    print("\n---------------------------------")
    print("✅ All Tests Passed! Great job.")
    print("---------------------------------")
    # Optional: Print the final list to see it
    for log in result:
        print(log)

