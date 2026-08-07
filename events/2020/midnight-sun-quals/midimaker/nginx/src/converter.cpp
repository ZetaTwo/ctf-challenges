#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <byteswap.h>

#define q	10		  /* for 2^3 points */
#define N	(1<<q)	  /* N-point FFT, iFFT */

typedef float real;
typedef struct{real Re; real Im;} complex;

#ifndef PI
# define PI	3.14159265358979323846264338327950288
#endif

const int32_t NOTE_THRESHOLD = 120000;
const int32_t MAX_INTENSITY= 10000000;

/* Print a vector of complexes as ordered pairs. */
static void
print_vector(
	     const char *title,
	     complex *x,
	     int n)
{
  int i;
  printf("%s (dim=%d):", title, n);
  for(i=0; i<n; i++ ) printf(" %5.2f,%5.2f ", x[i].Re,x[i].Im);
  putchar('\n');
  return;
}

static void
print_vector_abs(
	     const char *title,
	     complex *x,
	     int n)
{
  int i;
  printf("%s (dim=%d):", title, n);
  for(i=0; i<n; i++ ) printf(" %5.2f ", sqrt(x[i].Re*x[i].Re+x[i].Im*x[i].Im));
  putchar('\n');
  return;
}

// Stolen from here: https://www.math.wustl.edu/~victor/mfmm/fourier/fft.c
/*
   fft(v,N):
   [0] If N==1 then return.
   [1] For k = 0 to N/2-1, let ve[k] = v[2*k]
   [2] Compute fft(ve, N/2);
   [3] For k = 0 to N/2-1, let vo[k] = v[2*k+1]
   [4] Compute fft(vo, N/2);
   [5] For m = 0 to N/2-1, do [6] through [9]
   [6]   Let w.re = cos(2*PI*m/N)
   [7]   Let w.im = -sin(2*PI*m/N)
   [8]   Let v[m] = ve[m] + w*vo[m]
   [9]   Let v[m+N/2] = ve[m] - w*vo[m]
 */
void
fft( complex *v, int n, complex *tmp )
{
  if(n>1) {			/* otherwise, do nothing and return */
    int k,m;    complex z, w, *vo, *ve;
    ve = tmp; vo = tmp+n/2;
    for(k=0; k<n/2; k++) {
      ve[k] = v[2*k];
      vo[k] = v[2*k+1];
    }
    fft( ve, n/2, v );		/* FFT on even-indexed elements of v[] */
    fft( vo, n/2, v );		/* FFT on odd-indexed elements of v[] */
    for(m=0; m<n/2; m++) {
      w.Re = cos(2*PI*m/(double)n);
      w.Im = -sin(2*PI*m/(double)n);
      z.Re = w.Re*vo[m].Re - w.Im*vo[m].Im;	/* Re(w*vo[m]) */
      z.Im = w.Re*vo[m].Im + w.Im*vo[m].Re;	/* Im(w*vo[m]) */
      v[  m  ].Re = ve[m].Re + z.Re;
      v[  m  ].Im = ve[m].Im + z.Im;
      v[m+n/2].Re = ve[m].Re - z.Re;
      v[m+n/2].Im = ve[m].Im - z.Im;
    }
  }
  return;
}

const size_t FRAME_SIZE = 1024;

int16_t frame_buffer2[FRAME_SIZE];
int16_t frame_buffer[FRAME_SIZE];

#pragma pack(push, 1)
typedef struct {
    uint32_t magic;
    uint32_t file_size;
    uint32_t magic2;
} wav_header;

typedef struct {
    uint32_t magic_fmt;
    uint32_t chunk_len;
    uint16_t format_type;
    uint16_t num_channels;
    uint32_t sample_rate;
    uint32_t bytes_per_second;
    uint16_t total_bits_per_sample;
    uint16_t bits_per_sample;
} chunk_fmt;

typedef struct {
    char magic_chunk[4];
    uint32_t data_size;
} chunk_generic;

typedef struct {
    char midi_chunk_type[4];
    uint32_t data_size;
} midi_chunk;

typedef struct {
    char midi_chunk_type[4];
    uint32_t data_size;
    uint16_t midi_format;
    uint16_t midi_tracks;
    uint16_t midi_division;
} midi_header_chunk;

typedef struct {
    uint8_t delta_t;
    uint8_t status_byte;
    uint8_t key_pressed;
    uint8_t velocity;
} midi_note_event;
#pragma pack(pop)

class BaseConverter {
public:
    virtual int Convert(FILE *wav_file, FILE* midi_file, size_t data_size, chunk_fmt *format) = 0;
    virtual int Cleanup(int16_t *tmp_buffer) = 0;
    virtual ~BaseConverter() {
    }
};

class MidiConverter : public BaseConverter {
public:
    virtual int Cleanup(int16_t *tmp_buffer) {
        memset(tmp_buffer, 0, FRAME_SIZE);
        return 0;
    }
    virtual int Convert(FILE *wav_file, FILE* midi_file, size_t data_size, chunk_fmt *format) {
#ifdef DEBUG
        fprintf(stderr, "Vtable? %p\n", ((void**)this->velocities)[-1]);
#endif
        memset(this->velocities, 0, sizeof(this->velocities));
        size_t total_data_read = 0;
#ifdef DEBUG
        fprintf(stderr, "Data: %lu\n", data_size);
#endif

        uint32_t last_t_packet = 0;
        uint32_t cur_t = 0;
        uint32_t num_note_events_written = 0;
        midi_note_event midi_note_event;
        

        while(true) {
            complex v[N], scratch[N];
            size_t num_read = 2*fread(frame_buffer, 2, FRAME_SIZE, wav_file);

#ifdef DEBUG
            fprintf(stderr, "Read: %lu\n", num_read);
#endif

            if(num_read == 0) {
                fprintf(stderr, "Unexpected end of file.\n");
                exit(-1);
            }
            total_data_read += num_read;

            int k;
            for(k=0; k<N; k++) {
                v[k].Re = (real)frame_buffer[k];
                v[k].Im = 0;
            }
            //print_vector("orig", v, N);
            fft( v, N, scratch );
            for(size_t freq_idx = 1; freq_idx < N/2; freq_idx++) {
                real intensity = sqrt(v[freq_idx].Im*v[freq_idx].Im + v[freq_idx].Re*v[freq_idx].Re);
                real frequency = (format->sample_rate*freq_idx)/((real)N);
                int32_t note_index = 12*log2(frequency/440)+69;

                int32_t velocity;
                if(intensity < NOTE_THRESHOLD) {
                    velocity = 0;
                } else {
                     velocity = (intensity - NOTE_THRESHOLD) /
                                    ((MAX_INTENSITY-NOTE_THRESHOLD)/127);
                }

                if(((unsigned)velocity) > 127) {
                    velocity = 127;
                }
                this->velocities[note_index] = velocity;

#ifdef DEBUG
                fprintf(stderr, "Freq: %5.2f, Index: %d, Intensity: %5.2f, Velocity: %d, Prev: %d\n", frequency, note_index, intensity, velocity, this->velocities[note_index]);
#endif

                midi_note_event.delta_t = (uint8_t)(cur_t - last_t_packet);
                midi_note_event.key_pressed = (uint8_t)(note_index & 0x7F);
                midi_note_event.velocity = (uint8_t)(velocity & 0x7F);
                midi_note_event.status_byte = 0x90;
                last_t_packet = 0;
                fwrite(&midi_note_event, sizeof(midi_note_event), 1, midi_file);
                num_note_events_written++;
                //this->durations[note_index] = 0;


#ifdef DEBUG
                //fprintf(stderr, "Freq: %5.2f, Index: %d, Intensity: %5.2f, Velocity: %d\n", frequency, note_index, intensity, velocity);
#endif

                
            }

            //print_vector(" FFT", v, N);
            //print_vector_abs(" FFT", v, N);

            if(data_size <= total_data_read) {
                break;
            }
            cur_t++;
        }

        fseek(midi_file, -sizeof(midi_note_event)*num_note_events_written - 4, SEEK_CUR);
        uint32_t channel_data_size = __bswap_32(sizeof(midi_note_event)*num_note_events_written);
        fwrite(&channel_data_size, sizeof(uint32_t), 1, midi_file);

        /*
        The idea here is that by setting the bitrate _really_ low (1?), the frequencies will be extremely small (1/1024 Hz), this will make the note_index become negative.
        This negative offset will then index into the vtable pointer which can be overwritten like the cheat setup below.
        */
        
        return 0;
    }

    virtual ~MidiConverter() {
#ifdef DEBUG
    fprintf(stderr, "~MidiConverter called\n");
#endif
    }
private:
    uint8_t velocities[128];
    //uint8_t durations[128];
};

class Midi20Converter : public BaseConverter {
public:
    virtual int Cleanup(int16_t *tmp_buffer) {
        memset(tmp_buffer, 0, FRAME_SIZE);
        return 0;
    }
    virtual int Convert(FILE *wav_file, FILE* midi_file, size_t data_size, chunk_fmt *format) {
        fprintf(stderr, "MIDI 2.0 conversion not yet implemented.\n");
        return -1;
    }

    virtual ~Midi20Converter() {
#ifdef DEBUG
    fprintf(stderr, "~Midi20Converter called\n");
#endif  
    }
private:
};

int main(int argc, char *argv[], char *envp[]) {
    if(argc < 3) {
        fprintf(stderr, "Usage: %s <wav_file> <midi_file>\n", argv[0]);
        return -1;
    }
    char *in_file = argv[1];
    char *out_file = argv[2];

    FILE *wav_file = fopen(in_file, "r");
    wav_header header;
    if(1 != fread(&header, sizeof(wav_header), 1, wav_file)) {
        fprintf(stderr, "Failed to read WAV header\n");
        return -1;
    }

    chunk_fmt file_fmt;
    if(1 != fread(&file_fmt, sizeof(file_fmt), 1, wav_file)) {
        fprintf(stderr, "Failed to read fmt chunk header\n");
        return -1;
    }

#ifdef DEBUG
    fprintf(stderr, "Num channels: %d BitsPerSample: %d\n", file_fmt.num_channels, file_fmt.bits_per_sample);
#endif

    if(file_fmt.num_channels != 1 || file_fmt.bits_per_sample != 16) {
        fprintf(stderr, "Converter only supports 1 channel 16 bit per sample WAV files.\n");
        return -1;
    }

    chunk_generic chunk;
    while(true) {
        if(1 != fread(&chunk, sizeof(chunk), 1, wav_file)) {
            fprintf(stderr, "Failed to read chunk header\n");
            return -1;
        }
        if(0 == strcmp(chunk.magic_chunk, "data")) {
            break;
        } else {
            fseek(wav_file, chunk.data_size + sizeof(chunk_generic), SEEK_CUR);
        }
    }

#ifdef DEBUG
    fprintf(stderr, "Data size: %d\n", chunk.data_size);
#endif

    FILE *midi_file = fopen(out_file, "w");

    // Create MIDI header
    midi_header_chunk midi_header_chunk;
    memcpy(midi_header_chunk.midi_chunk_type, "MThd", 4);
    midi_header_chunk.data_size = __bswap_32(6);
    midi_header_chunk.midi_format = __bswap_16(0);
    midi_header_chunk.midi_tracks = __bswap_16(1);
    midi_header_chunk.midi_division = __bswap_16(1);
    fwrite(&midi_header_chunk, sizeof(midi_header_chunk), 1, midi_file);

    midi_chunk midi_chunk;
    memcpy(midi_chunk.midi_chunk_type, "MTrk", 4);
    midi_chunk.data_size = __bswap_32(1337); // Fseek back and update;
    fwrite(&midi_chunk, sizeof(midi_chunk), 1, midi_file);

    BaseConverter *converter = new MidiConverter();
    converter->Convert(wav_file, midi_file, chunk.data_size, &file_fmt);
    converter->Cleanup(frame_buffer);
    delete converter; // This will reference the overwritten vtable and allow RIP control (PIE is disabled).

    char command[512];
    strcpy(command, "rm ");
    strcpy(command+3, in_file);
    system(command);

    return 0;
}
