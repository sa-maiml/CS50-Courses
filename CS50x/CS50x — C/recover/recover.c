#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[])
{
    // Check command-line arguments
    if (argc != 2)
    {
        printf("Usage: ./recover filename\n");
        return 1;
    }

    // Open the memory card
    FILE *file = fopen(argv[1], "r");
    if (file == NULL)
    {
        printf("Error opening file\n");
        return 1;
    }

    // Buffer for storing 512 bytes
    uint8_t buffer[512];
    // Output filename
    char filename[8];
    // Track if a JPEG is found
    int jpeg_found = 0;
    // Output file pointer for the current JPEG
    FILE *outptr = NULL;

    // Loop through the memory card
    while (fread(buffer, sizeof(buffer), 1, file) == 1)
    {
        // Check for the start of a JPEG file
        if (buffer[0] == 0xFF && buffer[1] == 0xD8 && buffer[2] == 0xFF && (buffer[3] >= 0xE0 && buffer[3] <= 0xEF))
        {
            // Close the previous file if it exists
            if (jpeg_found)
            {
                fclose(outptr);
            }
            // Create a new JPEG file name (000.jpg, 001.jpg, etc.)
            sprintf(filename, "%03d.jpg", jpeg_found);
            // Open the new JPEG file for writing
            outptr = fopen(filename, "w");
            if (outptr == NULL)
            {
                printf("Error creating output file\n");
                fclose(file);
                return 1;
            }
            jpeg_found++;
        }
        // Write the buffer to the output file if a JPEG has been found
        if (jpeg_found > 0)
        {
            fwrite(buffer, sizeof(buffer), 1, outptr);
        }
    }

    // Close the last file
    if (outptr != NULL)
    {
        fclose(outptr);
    }

    // Close the memory card
    fclose(file);

    return 0;
}