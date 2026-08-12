# Reversing: Copy Protection Challenge

NaCl documentation: https://nacl.cr.yp.to/

## Install

Runtime dependencies:
* nsjail
* libsodium

Build dependencies:
* libsodium

To build challenge
```
apt-get install libsodium-dev
pip3 install --user pynacl
./package.sh
```

To run on server
```
apt-get install libsodium23 protobuf-compiler libnl-route-3-dev pkg-config flex bison libprotobuf-dev
git clone https://github.com/google/nsjail.git
cd nsjail
make && cp nsjail /bin/
cd -
pip3 install --user pynacl
cd deploy
./run.sh
```
