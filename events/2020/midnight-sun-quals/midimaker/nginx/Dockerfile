FROM nginx:alpine

# set up php-fpm
RUN apk update
RUN apk --update add \
        php7 \
        php7-bcmath \
        php7-dom \
        php7-fpm \
        php7-intl \
        php7-json \
        php7-mbstring \
        php7-opcache \
        php7-openssl \
        php7-posix \
        php7-session \
    && rm -rf /var/cache/apk/*

COPY ./config/flag.txt /flag.txt
COPY ./config/php.ini /etc/php7/conf.d/50-setting.ini
COPY ./config/php-fpm.conf /etc/php7/php-fpm.conf
COPY ./php /var/www/php

COPY ./config/nginx.conf /etc/nginx/nginx.conf
COPY ./config/conf.d/default.conf /etc/nginx/conf.d/default.conf
COPY ./files /var/files
RUN mkdir -p /var/files/binaries
COPY ./src/converter /var/files/binaries/converter.bin

COPY ./config/entry.sh /entry.sh
RUN chmod +x /entry.sh

CMD ["/entry.sh"]
