import { Component, Input } from '@angular/core';

export interface User {
  id: number;
  name: string;
  email: string;
  avatar?: string; // Optional profile picture URL
}

@Component({
  selector: 'app-user-profile',
  template: `
    <div class="profile-card">
      <img *ngIf="user.avatar" [src]="user.avatar" [alt]="'Profile picture of ' + user.name" class="profile-pic">
      <h2>{{ user.name }}</h2>
      <p class="email">Email: {{ user.email }}</p>
    </div>
  `,
  styles: [`
    .profile-card {
      border: 1px solid #ccc;
      border-radius: 8px;
      padding: 16px;
      width: 300px;
      text-align: center;
      box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .profile-pic {
      width: 100px;
      height: 100px;
      border-radius: 50%;
      object-fit: cover;
    }
    h2 {
      margin: 8px 0 4px;
    }
    .email {
      color: #666;
    }
  `]
})
export class UserProfileComponent {
  @Input() user!: User;
 // You could add more logic here, like editing the profile
}