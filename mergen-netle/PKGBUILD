pkgname=ip-os-detector
pkgver=1.0
pkgrel=1
pkgdesc="IP operating system information lookup"
arch=('any')
license=('MIT')
depends=('python' 'python-requests')
source=('ip-os-detector.py')
sha256sums=('SKIP')

package() {
    install -Dm755 "$srcdir/ip-os-detector.py" \
        "$pkgdir/usr/bin/ip-os-detector"
}
