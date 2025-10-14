# Класс Puppet для настройки сети
class NetworkConfig {
  # Параметры по умолчанию для интерфейса
  $interface_name = 'eth0',
  $ip_address = '192.168.1.10',
  $netmask = '255.255.255.0',
  $gateway = '192.168.1.1',
  $dns_servers = ['8.8.8.8', '8.8.4.4'],
) {
  # Ресурс для управления файлом конфигурации интерфейса
  # В данном примере используется файловая система Debian/Ubuntu
  file { "/etc/network/interfaces.d/${interface_name}":
    ensure  => file,
    owner   => 'root',
    group   => 'root',
    mode    => '0644',
    content => template('network/interface.erb'),
  }

  # Ресурс для управления файлом resolv.conf
  file { '/etc/resolv.conf':
    ensure  => file,
    owner   => 'root',
    group   => 'root',
    mode    => '0644',
    content => template('network/resolv.conf.erb'),
  }

  # Опционально: перезапуск службы сети для применения изменений
  # service { 'networking':
  #   enable => true,
  #   ensure => running,
  #   subscribe => File["/etc/network/interfaces.d/${interface_name}"],
  # }
}