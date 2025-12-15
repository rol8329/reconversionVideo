
const videoGrid = document.getElementById('video-grid');
const myVideo = document.createElement('video');
myVideo.muted = true;

let myVideoStream;
navigator.mediaDevices.getUserMedia({
    video: true,
    audio: true
}).then(stream => {
    myVideoStream = stream;
    addVideoStream(myVideo, stream);
});

const socket = new WebSocket('ws://' + window.location.host + '/ws/video-chat/');

socket.onmessage = (e) => {
    const data = JSON.parse(e.data);
    if (data.type === 'offer') {
        handleOffer(data.offer, data.sender);
    } else if (data.type === 'answer') {
        handleAnswer(data.answer);
    } else if (data.type === 'candidate') {
        handleCandidate(data.candidate);
    }
};

let peerConnection;
const peerConnections = {};

function createPeerConnection(sender) {
    const pc = new RTCPeerConnection();

    pc.onicecandidate = (event) => {
        if (event.candidate) {
            socket.send(JSON.stringify({ type: 'candidate', candidate: event.candidate, recipient: sender }));
        }
    };

    pc.ontrack = (event) => {
        const theirVideo = document.createElement('video');
        addVideoStream(theirVideo, event.streams[0]);
    };

    myVideoStream.getTracks().forEach(track => {
        pc.addTrack(track, myVideoStream);
    });

    return pc;
}

function handleOffer(offer, sender) {
    peerConnection = createPeerConnection(sender);
    peerConnections[sender] = peerConnection;
    peerConnection.setRemoteDescription(new RTCSessionDescription(offer));
    peerConnection.createAnswer().then(answer => {
        peerConnection.setLocalDescription(answer);
        socket.send(JSON.stringify({ type: 'answer', answer: answer, recipient: sender }));
    });
}

function handleAnswer(answer) {
    peerConnection.setRemoteDescription(new RTCSessionDescription(answer));
}

function handleCandidate(candidate) {
    peerConnection.addIceCandidate(new RTCIceCandidate(candidate));
}

function addVideoStream(video, stream) {
    video.srcObject = stream;
    video.addEventListener('loadedmetadata', () => {
        video.play();
    });
    videoGrid.append(video);
}

socket.onopen = () => {
    // Inform the server that a new user has joined
    socket.send(JSON.stringify({ type: 'join' }));
};
