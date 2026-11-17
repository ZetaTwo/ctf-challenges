FROM alpine:3.20
RUN apk add --no-cache openssh-server \
 && adduser -D level1 \
 && echo "level1:level1" | chpasswd \
 && ssh-keygen -A \
 && sed -i 's/^#*PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config
COPY static/flag.txt /home/level1/flag.txt
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D", "-e"]
