// Service worker for background notifications
let wsConnection = null;

self.addEventListener('install', event => {
    console.log('Service Worker installing.');
    self.skipWaiting();
});

self.addEventListener('activate', event => {
    console.log('Service Worker activating.');
    event.waitUntil(clients.claim());
});

self.addEventListener('message', event => {
    if (event.data && event.data.type === 'alert') {
        // Show push notification
        self.registration.showNotification('🚨 Flood Alert - ' + event.data.district, {
            body: event.data.message,
            icon: '/static/alert-icon.png',
            badge: '/static/alert-icon.png',
            tag: 'flood-alert',
            requireInteraction: true,
            silent: false,
            actions: [
                {action: 'view', title: 'View Details'},
                {action: 'stop', title: 'Stop Alarm'},
                {action: 'dismiss', title: 'Dismiss'}
            ]
        });
    }
    
    // Handle stop alarm command from page
    if (event.data && event.data.type === 'stop_alarm') {
        // Close all flood alert notifications
        self.registration.getNotifications({tag: 'flood-alert'}).then(notifications => {
            notifications.forEach(notification => notification.close());
        });
        
        // Notify all clients to stop audio
        event.waitUntil(
            clients.matchAll().then(clientList => {
                clientList.forEach(client => {
                    client.postMessage({type: 'stop_audio'});
                });
            })
        );
    }
});

self.addEventListener('notificationclick', event => {
    event.notification.close();

    if (event.action === 'view') {
        // Open the web app
        event.waitUntil(
            clients.openWindow(self.location.origin)
        );
    } else if (event.action === 'stop') {
        // Stop alarm from notification action
        event.waitUntil(
            clients.matchAll().then(clientList => {
                clientList.forEach(client => {
                    client.postMessage({type: 'stop_audio'});
                });
            })
        );
        
        // Also send stop request to server
        fetch(self.location.origin + '/stop-alarm', {
            method: 'POST'
        }).catch(err => console.log('Stop alarm request failed:', err));
    }
    // For 'dismiss', just close the notification (default behavior)
});
