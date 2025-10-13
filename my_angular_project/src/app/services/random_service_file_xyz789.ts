// Этот файл импортирует и использует сервис, созданный ранее.
import { DataService } from './data.service';

// Просто для демонстрации, что сервис можно использовать.
class ExampleUsage {
  constructor(private dataService: DataService) {}

  loadAndPrintData(): void {
    this.dataService.getData().subscribe(data => {
      console.log('Данные получены:', data);
    });
  }
}