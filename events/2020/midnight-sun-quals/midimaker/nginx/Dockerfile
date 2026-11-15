FROM nginx:alpine

# set up php-fpm
RUN apk update
RUN apk --update add \
        php83 \
        php83-bcmath \
        php83-dom \
        php83-fpm \
        php83-intl \
        php83-mbstring \
        php83-opcache \
        php83-openssl \
        php83-posix \
        php83-session \
    && rm -rf /var/cache/apk/*

COPY ./config/flag.txt /flag.txt
COPY ./config/php.ini /etc/php83/conf.d/50-setting.ini
COPY ./config/php-fpm.conf /etc/php83/php-fpm.conf
COPY ./php /var/www/php

COPY ./config/nginx.conf /etc/nginx/nginx.conf
COPY ./config/conf.d/default.conf /etc/nginx/conf.d/default.conf
COPY ./files /var/files
RUN mkdir -p /var/files/binaries
COPY ./src/converter /var/files/binaries/converter.bin

COPY ./config/entry.sh /entry.sh
RUN chmod +x /entry.sh

CMD ["/entry.sh"]
