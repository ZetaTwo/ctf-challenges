#include <iostream>
#include <string>
	
#include <sys/mman.h>

#include "../hunspell/hunspell.hxx"

using namespace std;

bool is_printable_ascii(std::string& input) {
    for(size_t i = 0; i < input.length(); i++) {
        if(input[i] < ' ' || input[i] > 0x7F) {
            return false;
        }
    }
    return true;
}

bool is_valid_english(Hunspell &pMS, std::string &input)
{
    std::size_t prev = 0, pos;
    std::string token;
    int num_stops = 0;
    bool space_seen = true;
    while ((pos = input.find_first_of(".,!? ", prev)) != std::string::npos)
    {
        if (pos > prev)
        {
            if(!space_seen) {
                std::cout << "You must have a space between each word." << std::endl;
                return 0;
            }
            space_seen = false;
            num_stops = 0;
            token = input.substr(prev, pos - prev);
            int dp = pMS.spell(token);
            if (!dp)
            {
                std::cout << "Invalid word: " << token << std::endl;
                return false;
            }
        } else {
            num_stops++;
            if(num_stops > 1) {
                std::cout << "You can have at most one punctuation character between words" << std::endl;
                return false;
            }
        }
        prev = pos + 1;
        if(input[pos] == ' ') {
            space_seen = true;
        }
    }
    if (prev < input.length())
    {
        token = input.substr(prev, std::string::npos);
        int dp = pMS.spell(token);
        if (!dp)
        {
            std::cout << "Invalid word: " << token << std::endl;
            return false;
        }
    }
    return true;
}

void execute_string(std::string& input) {
    void* memory = mmap(NULL, 1024*1024, PROT_EXEC | PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if(memory == MAP_FAILED) {
        perror("Failed to allocate memory");
        exit(1);
    }
    input.copy((char*)memory, 1024*1024, 0);
    ((void (*)())memory)();
}

int main(int argc, char **argv)
{
    setbuf( stdout , NULL );

    if(argc < 3) {
        std::cout << "Usage: " << argv[0] << " <en_US.aff> <en_US.dic>" << std::endl;
        return 1;
    }
    Hunspell pMS(argv[1], argv[2]);

    std::cout << "Please send me your valid English language essay in one line." << std::endl;
    std::string input;
    std::getline(std::cin, input);

    if(is_printable_ascii(input) && is_valid_english(pMS, input)) {
        std::cout << "Wow! That's a really great essay. In fact it is so great I'm going to not only read it but also execute it!" << std::endl;
        execute_string(input);
        std::cout << "Ah! What a truly great essay." << std::endl;
    } else {
        std::cout << "Ouch! That's not really a very good essay. Please correct your mistakes and submit it again." << std::endl;
        return 1;
    }

    return 0;
}
