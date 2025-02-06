def split_ics_file(input_file, max_size_mb=10, output_prefix='calendar_part_'):

    # Convert MB to bytes for comparison
    max_size = max_size_mb * 1024 * 1024
    
    # Read the original file
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract the calendar's header and footer
    header = content[:content.find('BEGIN:VEVENT')]
    footer = 'END:VCALENDAR'
    
    # Split into individual events
    events = content.split('BEGIN:VEVENT')[1:]
    events = ['BEGIN:VEVENT' + event for event in events]
    
    # Initialize variables for splitting
    current_chunk = []
    current_size = len(header.encode('utf-8')) + len(footer.encode('utf-8'))
    chunk_number = 1
    
    # Process each event
    for event in events:
        event_size = len(event.encode('utf-8'))
        
        if current_size + event_size > max_size:
            # Write current chunk to file
            write_chunk(header, current_chunk, footer, 
                       f'{output_prefix}{chunk_number}.ics')
            # Start new chunk
            current_chunk = [event]
            current_size = len(header.encode('utf-8')) + \
                          len(footer.encode('utf-8')) + event_size
            chunk_number += 1
        else:
            current_chunk.append(event)
            current_size += event_size
    
    # Write the last chunk if it contains any events
    if current_chunk:
        write_chunk(header, current_chunk, footer,
                   f'{output_prefix}{chunk_number}.ics')

def write_chunk(header, events, footer, output_file):
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(header)
        for event in events:
            f.write(event)
        f.write(footer)

# Usage example
split_ics_file('calendar-to-split.ics', max_size_mb=9.5)  # Using 9.5MB to be safe