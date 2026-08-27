import { Component, EventEmitter, Input, OnChanges, OnInit, Output, SimpleChanges } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-search-bar',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './search-bar.html',
  styleUrl: './search-bar.css'
})
export class SearchBar implements OnInit, OnChanges {
  @Input() initialQuery: string = '';
  @Output() search = new EventEmitter<string>();
  query: string = '';

  ngOnInit(): void {
    if (this.initialQuery) {
      this.query = this.initialQuery;
    }
  }

  ngOnChanges(changes: SimpleChanges): void {
    if (changes['initialQuery'] && changes['initialQuery'].currentValue !== undefined) {
      this.query = changes['initialQuery'].currentValue;
    }
  }

  onSearch(): void {
    this.search.emit(this.query.trim());
  }

  onClear(): void {
    this.query = '';
    this.search.emit('');
  }
}
