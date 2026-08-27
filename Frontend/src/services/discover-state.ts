import { Injectable, signal } from '@angular/core';
import { Book } from './book-api';

@Injectable({
  providedIn: 'root'
})
export class DiscoverState {
  readonly searchQuery = signal<string>('');
  readonly searchResults = signal<Book[] | null>(null);

  setSearch(query: string, results: Book[] | null): void {
    this.searchQuery.set(query);
    this.searchResults.set(results);
  }

  clear(): void {
    this.searchQuery.set('');
    this.searchResults.set(null);
  }
}
